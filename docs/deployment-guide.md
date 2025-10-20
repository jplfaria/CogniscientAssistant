# AI Co-Scientist Deployment Guide

## Overview

This guide provides comprehensive instructions for deploying the AI Co-Scientist system in production environments, from single-server setups to distributed Kubernetes clusters.

## Table of Contents

1. [Deployment Options](#deployment-options)
2. [Prerequisites](#prerequisites)
3. [Single Server Deployment](#single-server-deployment)
4. [Kubernetes Deployment](#kubernetes-deployment)
5. [Configuration Management](#configuration-management)
6. [Security](#security)
7. [Monitoring and Operations](#monitoring-and-operations)
8. [Backup and Recovery](#backup-and-recovery)
9. [Scaling](#scaling)
10. [Troubleshooting](#troubleshooting)

## Deployment Options

### Option 1: Single Server (Development/Small Teams)
- **Best for**: Individual researchers, small teams (1-10 users)
- **Requirements**: Single Linux server, 8GB+ RAM, 4+ CPU cores
- **Cost**: Low
- **Complexity**: Simple

### Option 2: Docker Compose (Medium Teams)
- **Best for**: Research groups (10-50 users)
- **Requirements**: Docker host with 16GB+ RAM
- **Cost**: Medium
- **Complexity**: Moderate

### Option 3: Kubernetes (Enterprise/Large Scale)
- **Best for**: Institutions, large research collaborations (50+ users)
- **Requirements**: Kubernetes cluster
- **Cost**: Higher
- **Complexity**: Advanced

## Prerequisites

### System Requirements

**Minimum (Development)**:
- Python 3.11+
- 8GB RAM
- 4 CPU cores
- 50GB disk space
- Ubuntu 22.04 LTS or later

**Recommended (Production)**:
- Python 3.11+
- 16GB RAM
- 8 CPU cores
- 200GB SSD disk space
- Ubuntu 22.04 LTS

**Large Scale (Kubernetes)**:
- Kubernetes 1.28+
- 3+ worker nodes
- 32GB RAM per node
- 16 CPU cores per node
- Shared storage (NFS, Ceph, or cloud storage)

### External Dependencies

1. **Argo Gateway Access**
   - VPN connection (if required)
   - API credentials
   - Rate limits configured

2. **OAuth 2.1 Provider** (for authentication)
   - Configure OAuth app
   - Set redirect URIs
   - Generate client credentials

3. **Database** (optional, for enhanced persistence)
   - PostgreSQL 14+ recommended
   - Or file-based storage (default)

## Single Server Deployment

### Step 1: Prepare Server

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo apt install -y python3.11 python3.11-venv python3-pip

# Install system dependencies
sudo apt install -y git build-essential libpq-dev
```

### Step 2: Clone and Install

```bash
# Create application user
sudo useradd -m -s /bin/bash coscientist
sudo su - coscientist

# Clone repository
git clone https://github.com/your-org/CogniscientAssistant.git
cd CogniscientAssistant

# Create virtual environment
python3.11 -m venv .venv
source .venv/bin/activate

# Install application
pip install -e .

# Install production dependencies
pip install gunicorn uvicorn[standard]
```

### Step 3: Configure Environment

```bash
# Copy and edit configuration
cp .env.example .env
nano .env
```

Required environment variables:
```bash
# Argo Gateway
ARGO_PROXY_URL=http://localhost:8000/v1
ARGO_API_KEY=your-api-key

# OAuth
OAUTH_CLIENT_ID=your-client-id
OAUTH_CLIENT_SECRET=your-client-secret
OAUTH_REDIRECT_URI=https://your-domain.com/auth/callback

# Storage
CONTEXT_MEMORY_PATH=/var/lib/coscientist/context
SAFETY_LOG_PATH=/var/lib/coscientist/safety_logs

# Logging
LOG_LEVEL=INFO
LOG_FILE=/var/log/coscientist/app.log
```

### Step 4: Create System Service

Create `/etc/systemd/system/coscientist.service`:

```ini
[Unit]
Description=AI Co-Scientist Service
After=network.target

[Service]
Type=notify
User=coscientist
Group=coscientist
WorkingDirectory=/home/coscientist/CogniscientAssistant
Environment="PATH=/home/coscientist/CogniscientAssistant/.venv/bin"
ExecStart=/home/coscientist/CogniscientAssistant/.venv/bin/python -m src.cli.main serve
Restart=on-failure
RestartSec=10s

# Security
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/coscientist /var/log/coscientist

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable coscientist
sudo systemctl start coscientist
sudo systemctl status coscientist
```

### Step 5: Configure Argo Proxy

Create `/etc/systemd/system/argo-proxy.service`:

```ini
[Unit]
Description=Argo Gateway Proxy
After=network.target

[Service]
Type=simple
User=coscientist
ExecStart=/home/coscientist/CogniscientAssistant/.venv/bin/argo-proxy
Restart=on-failure
RestartSec=5s

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable argo-proxy
sudo systemctl start argo-proxy
```

### Step 6: Configure Nginx (Reverse Proxy)

Install Nginx:
```bash
sudo apt install -y nginx certbot python3-certbot-nginx
```

Create `/etc/nginx/sites-available/coscientist`:

```nginx
upstream coscientist {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name your-domain.com;

    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    # SSL certificates (managed by certbot)
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;

    # Security headers
    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;

    # Proxy to application
    location / {
        proxy_pass http://coscientist;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # Timeouts for long-running operations
        proxy_read_timeout 300s;
        proxy_connect_timeout 300s;
        proxy_send_timeout 300s;
    }

    # WebSocket support (for MCP)
    location /mcp/ws {
        proxy_pass http://coscientist;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/coscientist /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# Get SSL certificate
sudo certbot --nginx -d your-domain.com
```

## Kubernetes Deployment

### Step 1: Prepare Kubernetes Cluster

Ensure you have:
- kubectl configured
- Helm 3.x installed
- Ingress controller (e.g., nginx-ingress)
- Certificate manager (cert-manager)

### Step 2: Create Namespace

```bash
kubectl create namespace coscientist
kubectl config set-context --current --namespace=coscientist
```

### Step 3: Create Secrets

```bash
# Create secret for Argo credentials
kubectl create secret generic argo-credentials \
  --from-literal=api-key=your-api-key \
  --from-literal=proxy-url=http://localhost:8000/v1

# Create secret for OAuth
kubectl create secret generic oauth-credentials \
  --from-literal=client-id=your-client-id \
  --from-literal=client-secret=your-client-secret

# Create ConfigMap for application config
kubectl create configmap coscientist-config \
  --from-file=config.yaml=k8s/config.yaml
```

### Step 4: Deploy Application

Create `k8s/deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: coscientist
  namespace: coscientist
spec:
  replicas: 3
  selector:
    matchLabels:
      app: coscientist
  template:
    metadata:
      labels:
        app: coscientist
    spec:
      containers:
      - name: coscientist
        image: your-registry/coscientist:latest
        ports:
        - containerPort: 8000
        env:
        - name: ARGO_API_KEY
          valueFrom:
            secretKeyRef:
              name: argo-credentials
              key: api-key
        - name: OAUTH_CLIENT_ID
          valueFrom:
            secretKeyRef:
              name: oauth-credentials
              key: client-id
        - name: OAUTH_CLIENT_SECRET
          valueFrom:
            secretKeyRef:
              name: oauth-credentials
              key: client-secret
        volumeMounts:
        - name: context-storage
          mountPath: /data/context
        - name: config
          mountPath: /etc/coscientist
        resources:
          requests:
            memory: "4Gi"
            cpu: "2"
          limits:
            memory: "8Gi"
            cpu: "4"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 10
          periodSeconds: 5
      volumes:
      - name: context-storage
        persistentVolumeClaim:
          claimName: context-storage-pvc
      - name: config
        configMap:
          name: coscientist-config
```

Create `k8s/service.yaml`:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: coscientist
  namespace: coscientist
spec:
  selector:
    app: coscientist
  ports:
  - port: 80
    targetPort: 8000
  type: ClusterIP
```

Create `k8s/ingress.yaml`:

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: coscientist
  namespace: coscientist
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
spec:
  ingressClassName: nginx
  tls:
  - hosts:
    - coscientist.your-domain.com
    secretName: coscientist-tls
  rules:
  - host: coscientist.your-domain.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: coscientist
            port:
              number: 80
```

Deploy:
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml

# Verify deployment
kubectl get pods
kubectl get svc
kubectl get ingress
```

### Step 5: Configure Persistent Storage

Create `k8s/pvc.yaml`:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: context-storage-pvc
  namespace: coscientist
spec:
  accessModes:
  - ReadWriteMany
  resources:
    requests:
      storage: 100Gi
  storageClassName: nfs-client  # Or your storage class
```

```bash
kubectl apply -f k8s/pvc.yaml
```

## Configuration Management

### Environment-Specific Configurations

Use different configs for dev/staging/prod:

```bash
# Development
export COSCIENTIST_ENV=development
export LOG_LEVEL=DEBUG

# Staging
export COSCIENTIST_ENV=staging
export LOG_LEVEL=INFO

# Production
export COSCIENTIST_ENV=production
export LOG_LEVEL=WARNING
```

### Configuration File Structure

`config.yaml`:
```yaml
environment: production

argo:
  proxy_url: ${ARGO_PROXY_URL}
  api_key: ${ARGO_API_KEY}
  timeout: 30
  retry_attempts: 3

oauth:
  client_id: ${OAUTH_CLIENT_ID}
  client_secret: ${OAUTH_CLIENT_SECRET}
  redirect_uri: ${OAUTH_REDIRECT_URI}
  scopes:
    - research:read
    - research:write
    - hypotheses:generate

storage:
  context_memory_path: /data/context
  safety_log_path: /data/safety_logs
  max_size_gb: 100
  backup_enabled: true

logging:
  level: INFO
  format: json
  rotation: daily
  retention_days: 30

performance:
  max_concurrent_tasks: 10
  worker_pool_size: 4
  request_timeout: 300

safety:
  trust_level: full_review
  log_all_operations: true
  alert_on_unsafe: true
```

## Security

### Authentication

1. **OAuth 2.1 with PKCE**
   - Configure OAuth provider
   - Use secure redirect URIs
   - Validate state parameter
   - Store tokens securely

2. **API Keys** (for programmatic access)
   - Generate unique keys per user
   - Rotate keys regularly
   - Use key prefixes for identification
   - Hash keys in database

### Authorization

Implement role-based access control (RBAC):

```yaml
roles:
  researcher:
    - research:read
    - research:write
    - hypotheses:read
    - hypotheses:generate

  admin:
    - research:*
    - hypotheses:*
    - system:manage
    - users:manage

  viewer:
    - research:read
    - hypotheses:read
```

### Network Security

1. **Firewall Rules**
   ```bash
   # Allow only necessary ports
   sudo ufw allow 22/tcp    # SSH
   sudo ufw allow 80/tcp    # HTTP (redirects to HTTPS)
   sudo ufw allow 443/tcp   # HTTPS
   sudo ufw enable
   ```

2. **TLS Configuration**
   - Use TLS 1.2+
   - Strong cipher suites
   - HSTS enabled
   - Certificate auto-renewal

3. **Rate Limiting**
   ```nginx
   limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;
   limit_req zone=api burst=20 nodelay;
   ```

### Data Security

1. **Encryption at Rest**
   - Encrypt sensitive files
   - Use encrypted volumes in Kubernetes
   - Secure key management (KMS)

2. **Encryption in Transit**
   - TLS for all connections
   - VPN for Argo Gateway
   - Mutual TLS for internal services

3. **Secrets Management**
   - Use Kubernetes Secrets
   - Or external secret managers (HashiCorp Vault, AWS Secrets Manager)
   - Never commit secrets to git

## Monitoring and Operations

### Health Checks

Implement health check endpoints:

```python
# src/cli/health.py
@app.get("/health")
async def health_check():
    """Basic health check."""
    return {"status": "healthy"}

@app.get("/ready")
async def readiness_check():
    """Readiness check - verify dependencies."""
    checks = {
        "argo_gateway": await check_argo_connection(),
        "context_memory": await check_memory_storage(),
        "task_queue": await check_queue_status()
    }

    if all(checks.values()):
        return {"status": "ready", "checks": checks}
    else:
        raise HTTPException(status_code=503, detail=checks)
```

### Logging

Configure structured logging:

```python
import logging
import json

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_obj = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName
        }
        return json.dumps(log_obj)

# Configure logger
handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logger = logging.getLogger("coscientist")
logger.addHandler(handler)
logger.setLevel(logging.INFO)
```

### Metrics Collection

Future implementation will include:
- Prometheus metrics endpoint
- Grafana dashboards
- Custom metrics for research workflows

See `src/monitoring/dashboard.py` (placeholder) for planned features.

### Alerting

Set up alerts for:
- High error rates
- API latency increases
- Queue depth exceeding limits
- Safety violations detected
- System resource exhaustion

## Backup and Recovery

### Backup Strategy

1. **Context Memory**
   ```bash
   # Daily backup script
   #!/bin/bash
   DATE=$(date +%Y%m%d)
   tar -czf /backups/context-$DATE.tar.gz /data/context/
   # Retain 30 days
   find /backups -name "context-*.tar.gz" -mtime +30 -delete
   ```

2. **Safety Logs**
   ```bash
   # Weekly backup
   tar -czf /backups/safety-logs-$DATE.tar.gz /data/safety_logs/
   ```

3. **Configuration**
   - Store in version control
   - Separate secrets in secure storage

### Recovery Procedures

1. **Data Recovery**
   ```bash
   # Stop service
   sudo systemctl stop coscientist

   # Restore from backup
   tar -xzf /backups/context-20250120.tar.gz -C /

   # Verify integrity
   python -m src.core.context_memory verify

   # Restart service
   sudo systemctl start coscientist
   ```

2. **Configuration Recovery**
   ```bash
   # Restore from git
   git checkout config/production.yaml

   # Restore secrets from secret manager
   kubectl create secret generic argo-credentials \
     --from-literal=api-key=$(get-from-vault)
   ```

## Scaling

### Horizontal Scaling

Increase replicas in Kubernetes:
```bash
kubectl scale deployment coscientist --replicas=5
```

Or use Horizontal Pod Autoscaler:
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: coscientist-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: coscientist
  minReplicas: 3
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

### Vertical Scaling

Increase resources per pod:
```yaml
resources:
  requests:
    memory: "8Gi"
    cpu: "4"
  limits:
    memory: "16Gi"
    cpu: "8"
```

### Database Scaling

If using PostgreSQL:
- Enable connection pooling (PgBouncer)
- Use read replicas for query-heavy workloads
- Partition large tables

## Troubleshooting

### Common Issues

#### Service Won't Start

```bash
# Check logs
sudo journalctl -u coscientist -f

# Common causes:
# - Missing environment variables
# - Argo Gateway unreachable
# - Port already in use
# - Permission issues

# Verify configuration
python -m src.cli.main validate-config
```

#### High Memory Usage

```bash
# Check memory usage
kubectl top pods
free -h

# Causes:
# - Too many concurrent operations
# - Memory leaks
# - Large context memory

# Solutions:
# - Reduce MAX_CONCURRENT_TASKS
# - Restart pods
# - Enable memory limits
```

#### Slow Performance

```bash
# Check metrics
kubectl exec -it coscientist-pod -- python -m src.cli.main metrics

# Causes:
# - High API latency (Argo)
# - Disk I/O bottleneck
# - Insufficient CPU

# Solutions:
# - Check Argo Gateway status
# - Use faster storage (SSD)
# - Scale horizontally
```

### Debug Mode

Enable debug logging:
```bash
export LOG_LEVEL=DEBUG
export ENABLE_TRACE=true
python -m src.cli.main serve
```

### Support

For deployment issues:
1. Check logs: `sudo journalctl -u coscientist`
2. Review GitHub Issues
3. Consult specifications in `specs/`

## Maintenance

### Regular Tasks

**Daily**:
- Review system health dashboards
- Check error logs
- Monitor API usage and costs

**Weekly**:
- Review backup success
- Check disk space usage
- Update security patches

**Monthly**:
- Review and rotate logs
- Update dependencies
- Test recovery procedures
- Review access controls

### Updates

```bash
# Backup first
./scripts/backup.sh

# Pull latest code
git pull origin main

# Update dependencies
pip install -e . --upgrade

# Run database migrations (if needed)
python -m src.cli.main migrate

# Restart service
sudo systemctl restart coscientist
```

### Kubernetes Updates

```bash
# Update deployment with zero downtime
kubectl set image deployment/coscientist \
  coscientist=your-registry/coscientist:v1.2.0 \
  --record

# Monitor rollout
kubectl rollout status deployment/coscientist

# Rollback if needed
kubectl rollout undo deployment/coscientist
```

## Conclusion

This deployment guide covers single-server, Docker, and Kubernetes deployments. Choose the option that best fits your scale and requirements. Always prioritize security and maintain regular backups.

For additional support, see:
- [User Guide](user-guide.md)
- [CLI User Guide](cli-user-guide.md)
- [API Reference](api-reference.md)
- [Environment Setup](environment-setup.md)
