import boto3
import logging
from datetime import datetime

logger = logging.getLogger()
logger.setLevel(logging.INFO)

ec2 = boto3.client('ec2')

def lambda_handler(event, context):
    logger.info("===== EC2 COST OPTIMIZER STARTED =====")
    logger.info(f"Execution Time: {datetime.utcnow()} UTC")

    stopped_instances = []
    skipped_instances = []

    try:
        response = ec2.describe_instances()

        for reservation in response['Reservations']:
            for instance in reservation['Instances']:

                instance_id = instance['InstanceId']
                state = instance['State']['Name']

                tags = {tag['Key']: tag['Value'] for tag in instance.get('Tags', [])}

                name = tags.get('Name', 'N/A')
                environment = tags.get('Environment', 'N/A')
                autostop = tags.get('AutoStop', 'False')

                logger.info(f"Checking Instance: {instance_id} | Name: {name} | State: {state}")

                if state == 'running' and environment == 'Dev' and autostop == 'True':
                    logger.info(f"Stopping instance: {instance_id} ({name})")
                    ec2.stop_instances(InstanceIds=[instance_id])
                    stopped_instances.append(instance_id)

                else:
                    reason = []

                    if state != 'running':
                        reason.append("Not running")
                    if environment != 'Dev':
                        reason.append("Not Dev environment")
                    if autostop != 'True':
                        reason.append("AutoStop not enabled")

                    logger.info(f"Skipping instance: {instance_id} ({name}) | Reason: {', '.join(reason)}")
                    skipped_instances.append(instance_id)

        logger.info("===== EXECUTION SUMMARY =====")
        logger.info(f"Stopped Instances: {stopped_instances}")
        logger.info(f"Skipped Instances: {skipped_instances}")

        return {
            'statusCode': 200,
            'body': {
                'stopped_instances': stopped_instances,
                'skipped_instances': skipped_instances
            }
        }

    except Exception as e:
        logger.error(f"ERROR OCCURRED: {str(e)}")
        raise e