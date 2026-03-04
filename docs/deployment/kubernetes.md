# Kubernetes Deployment

## Prerequisites

- Kubernetes cluster
- kubectl configured
- Docker images pushed to registry

## Deployment Steps

1. Create namespace:
   ```bash
   kubectl create namespace cloudguardian
   ```

2. Create secrets:
   ```bash
   kubectl create secret generic cloudguardian-secrets \
     --from-env-file=backend/.env \
     -n cloudguardian
   ```

3. Apply configurations:
   ```bash
   kubectl apply -f k8s/ -n cloudguardian
   ```

## Components

- **Deployments**: Backend and frontend
- **Services**: Expose applications
- **ConfigMaps**: Configuration
- **Secrets**: Sensitive data
- **Ingress**: External access

## Scaling

```bash
kubectl scale deployment cloudguardian-backend --replicas=3 -n cloudguardian
```

## Monitoring

- Health checks configured
- Metrics endpoints available
- Log aggregation ready

