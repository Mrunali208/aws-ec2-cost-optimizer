# 💰 AWS Automated Cost Optimizer (Lambda + EventBridge + EC2)

## 🚀 Project Overview

This project demonstrates a serverless cost optimization system on AWS that automatically stops unnecessary EC2 instances based on predefined conditions.

The system uses AWS Lambda and EventBridge Scheduler to monitor EC2 instances and stop them if they meet specific tagging criteria, helping reduce cloud costs efficiently.

---

## 🎯 Objectives

* Automate EC2 cost optimization
* Implement tag-based resource control
* Use serverless architecture for automation
* Schedule tasks without manual intervention
* Prevent unnecessary cloud spending

---

## 🧰 AWS Services Used

* AWS Lambda (Automation logic)
* Amazon EventBridge Scheduler (Time-based trigger)
* Amazon EC2 (Compute instances)
* AWS IAM (Permissions and roles)
* Amazon CloudWatch (Logs and monitoring)

---

## 🏗️ Architecture

### 🔹 Architecture Diagram (Simplified)

```
EventBridge Scheduler (Cron Job)
            │
            ▼
      AWS Lambda Function
            │
            ▼
   Amazon EC2 Instances
   (Filtered via Tags)
```

---

### 🔹 Architecture Flow

Scheduler → Lambda Trigger → Check EC2 → Apply Conditions → Stop Instances → Log Output

---

## ⚙️ Key Features

✔ Fully automated system (no manual intervention)
✔ Tag-based filtering for safe operations
✔ Prevents accidental shutdown of critical instances
✔ Detailed logging using CloudWatch
✔ Scalable and serverless

---

## 🏷️ Tagging Strategy

The system only stops EC2 instances that match:

```
Environment = Dev
AutoStop = True
```

---

## 🛠️ Implementation Steps

### 🔹 Step 1: Create IAM Role for Lambda

* Service: Lambda
* Permissions:

  * AmazonEC2FullAccess
  * CloudWatchLogsFullAccess

---

### 🔹 Step 2: Create Lambda Function

* Function Name: `ec2-cost-optimizer`
* Runtime: Python
* Attached IAM Role

---

### 🔹 Step 3: Add Lambda Code

The function:

* Fetches all EC2 instances
* Checks:

  * Instance state
  * Tags (Environment, AutoStop)
* Stops only matching instances
* Logs results

---

### 🔹 Step 4: Test Lambda Function

* Used test event
* Verified:

  * Instances stopped correctly
  * Non-matching instances skipped

---

### 🔹 Step 5: Setup EventBridge Scheduler

* Created schedule:

  * Runs every 5 minutes (testing)
* Target:

  * Lambda function (`ec2-cost-optimizer`)

---

### 🔹 Step 6: Automation

* Scheduler automatically triggers Lambda
* Lambda evaluates EC2 instances
* Matching instances are stopped without manual action

---

## 🧪 Testing & Output

✔ Lambda executed successfully
✔ Only tagged instances were stopped
✔ Non-tagged instances skipped safely
✔ Logs generated in CloudWatch

---

## 📸 Screenshots

### 🔹 Scheduler Configuration

<img src="screenshots/scheduler.png" width="700"/>

### 🔹 Lambda Execution Logs

<img src="screenshots/lambda-logs.png" width="700"/>

### 🔹 EC2 Before (Running)

<img src="screenshots/ec2-before.png" width="700"/>

### 🔹 EC2 After (Stopped Automatically)

<img src="screenshots/ec2-after.png" width="700"/>

---

## ⚠️ Challenges Faced

* Incorrect EventBridge rule configuration
* Confusion between Event Pattern and Schedule
* Cron expression errors
* IAM permission setup issues

---

## ✅ Solutions Implemented

* Switched to EventBridge Scheduler
* Used correct cron format
* Applied proper IAM roles
* Implemented tag-based filtering logic

---

## 📚 Key Learnings

* Serverless automation using AWS Lambda
* Event-driven architecture
* Importance of tagging in cloud resources
* Cost optimization strategies
* Debugging using CloudWatch logs

---

## 🚀 Future Improvements

* Add auto-start functionality for working hours
* Integrate CPU-based stopping logic
* Add notification system (SNS)
* Extend to other AWS services

---

## 👩‍💻 Author

Mrunali Patil
