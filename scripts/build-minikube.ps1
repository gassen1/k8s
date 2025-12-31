Write-Host "Building Docker images inside Minikube..." -ForegroundColor Cyan

# Sites
minikube image build -t sna-sites:1.0.0 ./services/sites

# Artefacts
minikube image build -t sna-artefacts:1.0.0 ./services/artefacts

# Fouilles
minikube image build -t sna-fouilles:1.0.0 ./services/fouilles

# Reservations
minikube image build -t sna-reservations:1.0.0 ./services/reservations

Write-Host "All images built successfully!" -ForegroundColor Green
