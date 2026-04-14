# AWS Deployment Guide

This guide covers multiple ways to deploy the Project Roadmap Dashboard to AWS.

## Prerequisites

- AWS Account
- AWS CLI installed and configured
- Docker installed (for containerized deployments)

## Option 1: AWS EC2 (Simplest)

### Step 1: Launch EC2 Instance

1. Go to EC2 Dashboard
2. Launch new instance:
   - AMI: Amazon Linux 2023 or Ubuntu 22.04
   - Instance type: t2.micro (free tier) or t2.small
   - Security group: Allow inbound on port 8501 and 22
   - Create/use existing key pair

### Step 2: Connect and Setup

```bash
# SSH into instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Update system
sudo yum update -y  # For Amazon Linux
# OR
sudo apt update && sudo apt upgrade -y  # For Ubuntu

# Install Python
sudo yum install python3 python3-pip -y  # Amazon Linux
# OR
sudo apt install python3 python3-pip python3-venv -y  # Ubuntu

# Clone/copy your project
# Upload files using scp or git clone

# Install dependencies
cd project-roadmap-dashboard
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run Streamlit
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

### Step 3: Keep it Running (Use systemd)

Create service file:

```bash
sudo nano /etc/systemd/system/streamlit.service
```

Add:

```ini
[Unit]
Description=Streamlit Dashboard
After=network.target

[Service]
Type=simple
User=ec2-user
WorkingDirectory=/home/ec2-user/project-roadmap-dashboard
Environment="PATH=/home/ec2-user/project-roadmap-dashboard/venv/bin"
ExecStart=/home/ec2-user/project-roadmap-dashboard/venv/bin/streamlit run app.py --server.port 8501 --server.address 0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable streamlit
sudo systemctl start streamlit
sudo systemctl status streamlit
```

### Step 4: Access Dashboard

Open browser: `http://your-ec2-public-ip:8501`

### Optional: Setup nginx Reverse Proxy

```bash
sudo yum install nginx -y

sudo nano /etc/nginx/conf.d/streamlit.conf
```

Add:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Start nginx:

```bash
sudo systemctl start nginx
sudo systemctl enable nginx
```

---

## Option 2: AWS ECS with Fargate (Containerized)

### Step 1: Build and Push Docker Image to ECR

```bash
# Create ECR repository
aws ecr create-repository --repository-name project-roadmap-dashboard

# Login to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

# Build image
docker build -t project-roadmap-dashboard .

# Tag image
docker tag project-roadmap-dashboard:latest YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/project-roadmap-dashboard:latest

# Push image
docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/project-roadmap-dashboard:latest
```

### Step 2: Create ECS Task Definition

Create `task-definition.json`:

```json
{
  "family": "project-roadmap-dashboard",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "256",
  "memory": "512",
  "containerDefinitions": [
    {
      "name": "streamlit-app",
      "image": "YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/project-roadmap-dashboard:latest",
      "portMappings": [
        {
          "containerPort": 8501,
          "protocol": "tcp"
        }
      ],
      "essential": true,
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/project-roadmap-dashboard",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

Register task:

```bash
aws ecs register-task-definition --cli-input-json file://task-definition.json
```

### Step 3: Create ECS Cluster and Service

```bash
# Create cluster
aws ecs create-cluster --cluster-name roadmap-dashboard-cluster

# Create service (requires VPC, subnets, security groups)
aws ecs create-service \
  --cluster roadmap-dashboard-cluster \
  --service-name roadmap-dashboard-service \
  --task-definition project-roadmap-dashboard \
  --desired-count 1 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx],securityGroups=[sg-xxx],assignPublicIp=ENABLED}"
```

### Step 4: Setup Application Load Balancer (Optional)

For production, add ALB in front of ECS service for better availability.

---

## Option 3: AWS App Runner (Easiest Managed Solution)

### Step 1: Push Code to GitHub/GitLab

Commit all files and push to repository.

### Step 2: Create App Runner Service

1. Go to AWS App Runner console
2. Click "Create service"
3. Choose "Source code repository"
4. Connect to GitHub/GitLab
5. Select repository and branch
6. Configure:
   - **Runtime**: Python 3
   - **Build command**: `pip install -r requirements.txt`
   - **Start command**: `streamlit run app.py --server.port 8501 --server.address 0.0.0.0`
   - **Port**: 8501
7. Configure instance: 1 vCPU, 2 GB memory
8. Create service

App Runner will automatically build and deploy. You'll get a URL like:
`https://xxxxx.us-east-1.awsapprunner.com`

---

## Option 4: AWS Elastic Beanstalk

### Step 1: Install EB CLI

```bash
pip install awsebcli
```

### Step 2: Initialize and Deploy

```bash
# Initialize
eb init -p python-3.11 project-roadmap-dashboard --region us-east-1

# Create environment and deploy
eb create roadmap-dashboard-env

# Open in browser
eb open
```

### Step 3: Update Application

```bash
eb deploy
```

---

## Cost Estimates (Monthly)

### EC2 (t2.micro)
- Instance: $8-10/month (free tier: $0)
- Storage: $1-2/month
- **Total**: ~$10/month (or free in first year)

### ECS Fargate
- 0.25 vCPU, 0.5 GB: ~$10-15/month
- Load Balancer (optional): ~$16/month
- **Total**: ~$10-30/month

### App Runner
- 1 vCPU, 2 GB: ~$25-30/month
- Auto-scaling: pay per use
- **Total**: ~$25-50/month

### Elastic Beanstalk
- Same as EC2 + load balancer
- **Total**: ~$20-30/month

---

## Security Best Practices

1. **Use HTTPS**:
   - Setup SSL certificate (AWS Certificate Manager)
   - Configure ALB/nginx with SSL

2. **Authentication**:
   - Add basic auth or OAuth
   - Use AWS Cognito for user management

3. **Network Security**:
   - Use security groups to restrict access
   - Deploy in private subnet with NAT gateway

4. **Environment Variables**:
   - Store sensitive configs in AWS Secrets Manager
   - Use IAM roles, not access keys

5. **Monitoring**:
   - Enable CloudWatch logs and metrics
   - Setup alarms for errors and high usage

---

## Recommended Approach

**For Quick Testing**: AWS EC2 (t2.micro)
**For Production**: AWS ECS with Fargate + ALB
**For Simplicity**: AWS App Runner
**For Python Apps**: AWS Elastic Beanstalk

Choose based on your:
- Budget
- Technical expertise
- Scalability requirements
- Management overhead preference
