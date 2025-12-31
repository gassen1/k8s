Write-Host "Testing SNA Microservices..." -ForegroundColor Cyan

$MINIKUBE_IP = minikube ip

# Testing Reservations via NodePort
Write-Host "`n[1] Testing Reservations (NodePort 30080):" -ForegroundColor White
curl "http://$($MINIKUBE_IP):30080/health"
curl "http://$($MINIKUBE_IP):30080/"

# Testing Sites (Internal via port-forward)
Write-Host "`n[2] Testing Sites (ClusterIP via port-forward 8081:80):" -ForegroundColor White
$job = Start-Job -ScriptBlock { kubectl port-forward svc/sites 8081:80 -n sna }
Start-Sleep -Seconds 5
curl "http://localhost:8081/health"
curl "http://localhost:8081/"
Stop-Job $job

# Testing HA for Artefacts
Write-Host "`n[3] Checking HA for Artefacts (3 replicas expected):" -ForegroundColor White
kubectl get pods -n sna -l app=artefacts

# Testing Monitoring
Write-Host "`n[4] Monitoring Status (metrics-server delay might occur):" -ForegroundColor White
kubectl top pods -n sna

Write-Host "`nTests completed!" -ForegroundColor Green
