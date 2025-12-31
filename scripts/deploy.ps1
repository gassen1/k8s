Write-Host "Deploying SNA components to Kubernetes..." -ForegroundColor Cyan

# Enable metric server if not enabled
minikube addons enable metrics-server

# Apply Namespace first
kubectl apply -f k8s/00-namespace.yaml

# Apply other manifests
kubectl apply -f k8s/

Write-Host "Deployment applied. Waiting for pods to be ready..." -ForegroundColor Yellow
kubectl get pods -n sna
