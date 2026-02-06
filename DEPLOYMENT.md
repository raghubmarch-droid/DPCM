# 🚀 Deployment Guide - DPCM Application

This guide covers different deployment options for the DPCM consent management system.

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Streamlit Cloud](#streamlit-cloud)
4. [AWS Deployment](#aws-deployment)
5. [Production Checklist](#production-checklist)

---

## 1. Local Development

### Prerequisites
- Python 3.8+
- pip package manager
- Groq API key

### Setup Steps

```bash
# 1. Navigate to project directory
cd dpcm_app

# 2. Create virtual environment (recommended)
python -m venv venv

# 3. Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Configure environment (optional)
cp .env.example .env
# Edit .env and add your GROQ_API_KEY

# 6. Run the application
streamlit run dpcm_app.py
```

### Access
- Open browser to `http://localhost:8501`
- Enter Groq API key in sidebar

---

## 2. Docker Deployment

### Prerequisites
- Docker installed
- Docker Compose (optional)

### Option A: Docker Build & Run

```bash
# 1. Build the image
docker build -t dpcm-app .

# 2. Run the container
docker run -p 8501:8501 \
  -e GROQ_API_KEY=your_api_key \
  dpcm-app

# 3. Access at http://localhost:8501
```

### Option B: Docker Compose

```bash
# 1. Set environment variables
export GROQ_API_KEY=your_api_key

# 2. Start services
docker-compose up -d

# 3. View logs
docker-compose logs -f

# 4. Stop services
docker-compose down
```

### Docker Commands

```bash
# View running containers
docker ps

# Access container shell
docker exec -it dpcm-consent-manager /bin/bash

# View logs
docker logs dpcm-consent-manager

# Restart container
docker restart dpcm-consent-manager
```

---

## 3. Streamlit Cloud

### Prerequisites
- GitHub account
- Streamlit Cloud account (free at share.streamlit.io)

### Deployment Steps

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourusername/dpcm-app.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your GitHub repository
   - Choose branch: `main`
   - Main file path: `dpcm_app.py`
   - Click "Deploy"

3. **Configure Secrets**
   - In Streamlit Cloud dashboard, go to app settings
   - Add secrets:
   ```toml
   GROQ_API_KEY = "your_api_key_here"
   ```

4. **Access Your App**
   - Your app will be live at: `https://yourusername-dpcm-app-xxxxx.streamlit.app`

### Advantages
✅ Free hosting
✅ Automatic SSL
✅ Auto-deploy on git push
✅ Easy secrets management
✅ No server maintenance

---

## 4. AWS Deployment

### Option A: AWS EC2

#### Prerequisites
- AWS account
- EC2 instance (t2.small or larger recommended)
- SSH key pair

#### Steps

```bash
# 1. Connect to EC2 instance
ssh -i your-key.pem ubuntu@your-ec2-public-ip

# 2. Update system
sudo apt-get update
sudo apt-get upgrade -y

# 3. Install Python and dependencies
sudo apt-get install python3-pip python3-venv -y

# 4. Clone repository or upload files
git clone https://github.com/yourusername/dpcm-app.git
cd dpcm-app

# 5. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 6. Install dependencies
pip install -r requirements.txt

# 7. Configure environment
cp .env.example .env
nano .env  # Add your GROQ_API_KEY

# 8. Run with nohup (keeps running after logout)
nohup streamlit run dpcm_app.py --server.port 8501 --server.address 0.0.0.0 &

# 9. Configure security group
# Allow inbound traffic on port 8501
```

#### Access
- `http://your-ec2-public-ip:8501`

#### Using Nginx (Recommended for Production)

```bash
# 1. Install Nginx
sudo apt-get install nginx -y

# 2. Configure Nginx
sudo nano /etc/nginx/sites-available/dpcm

# Add this configuration:
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}

# 3. Enable site
sudo ln -s /etc/nginx/sites-available/dpcm /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# 4. Install SSL certificate (optional but recommended)
sudo apt-get install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

### Option B: AWS Elastic Container Service (ECS)

```bash
# 1. Install AWS CLI
pip install awscli

# 2. Configure AWS credentials
aws configure

# 3. Create ECR repository
aws ecr create-repository --repository-name dpcm-app

# 4. Build and push Docker image
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin YOUR_AWS_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

docker build -t dpcm-app .
docker tag dpcm-app:latest YOUR_AWS_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/dpcm-app:latest
docker push YOUR_AWS_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/dpcm-app:latest

# 5. Create ECS cluster and service through AWS Console
```

---

## 5. Production Checklist

### Security
- [ ] Use HTTPS/SSL certificates
- [ ] Store API keys in environment variables or secrets manager
- [ ] Implement authentication (e.g., Streamlit-Authenticator)
- [ ] Set up firewall rules
- [ ] Regular security updates
- [ ] Enable CORS properly
- [ ] Implement rate limiting

### Performance
- [ ] Use caching for data operations
- [ ] Optimize database queries
- [ ] Enable CDN for static assets
- [ ] Monitor application performance
- [ ] Set up load balancing (if needed)

### Reliability
- [ ] Set up automated backups
- [ ] Implement logging and monitoring
- [ ] Configure health checks
- [ ] Set up auto-restart on failure
- [ ] Create disaster recovery plan

### Compliance
- [ ] Regular data backups
- [ ] Audit trail implementation
- [ ] Data retention policies
- [ ] Privacy policy updates
- [ ] DPDPA compliance review

### Monitoring
- [ ] Application logs
- [ ] Error tracking (e.g., Sentry)
- [ ] Performance monitoring (e.g., New Relic)
- [ ] Uptime monitoring (e.g., UptimeRobot)
- [ ] User analytics

### Environment Variables

```bash
# Production environment variables
GROQ_API_KEY=your_production_api_key
APP_ENV=production
LOG_LEVEL=WARNING
ENABLE_DEBUG=false
DATABASE_URL=postgresql://user:pass@host:5432/dbname
REDIS_URL=redis://localhost:6379
SESSION_SECRET=random_secret_key_here
```

### Recommended Production Setup

```
┌─────────────┐
│   Nginx     │ (Reverse Proxy, SSL)
└──────┬──────┘
       │
┌──────▼──────┐
│  Streamlit  │ (Application)
└──────┬──────┘
       │
┌──────▼──────┐
│ PostgreSQL  │ (Database)
└─────────────┘
```

---

## Cost Estimates

### Streamlit Cloud (Free Tier)
- **Cost**: $0/month
- **Limitations**: Public apps, community support

### AWS EC2 (t2.small)
- **Cost**: ~$17/month
- **Specs**: 1 vCPU, 2GB RAM

### AWS EC2 (t2.medium)
- **Cost**: ~$34/month
- **Specs**: 2 vCPU, 4GB RAM

### Groq API
- **Cost**: Free tier available
- **Limitations**: Rate limits apply

---

## Monitoring Commands

```bash
# Check application status
ps aux | grep streamlit

# View real-time logs
tail -f /path/to/logs/dpcm.log

# Check disk usage
df -h

# Check memory usage
free -m

# Check network connections
netstat -tuln | grep 8501
```

---

## Backup Strategy

### Application Backup
```bash
# Backup application code
tar -czf dpcm-backup-$(date +%Y%m%d).tar.gz /path/to/dpcm-app

# Upload to S3 (AWS)
aws s3 cp dpcm-backup-$(date +%Y%m%d).tar.gz s3://your-backup-bucket/
```

### Database Backup (if using PostgreSQL)
```bash
# Backup database
pg_dump -U dpcm_user dpcm_db > dpcm_db_backup_$(date +%Y%m%d).sql

# Restore database
psql -U dpcm_user dpcm_db < dpcm_db_backup_20250206.sql
```

---

## Troubleshooting

### Application won't start
```bash
# Check Python version
python --version

# Check installed packages
pip list

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

### Port already in use
```bash
# Find process using port 8501
sudo lsof -i :8501

# Kill the process
kill -9 <PID>
```

### Memory issues
```bash
# Increase swap space
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

---

## Support & Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **Docker Docs**: https://docs.docker.com
- **AWS Docs**: https://docs.aws.amazon.com
- **Groq Docs**: https://console.groq.com/docs

---

**Happy Deploying! 🚀**
