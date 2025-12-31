# Projet K8s - Gestion des Sites Archéologiques (SNA)

Ce projet implémente une architecture microservices modulaire sur Kubernetes pour la gestion du patrimoine archéologique tunisien.

## Pré-requis
- Docker Desktop
- Minikube
- Kubectl
- PowerShell (Windows)

## Quickstart (Lancement rapide)

1. **Démarrer Minikube** (si pas déjà fait) :
   ```powershell
   minikube start --driver=docker
   ```

2. **Builder les images** :
   ```powershell
   .\scripts\build-minikube.ps1
   ```

3. **Déployer l'infrastructure** :
   ```powershell
   .\scripts\deploy.ps1
   ```

4. **Vérifier le statut** :
   ```powershell
   kubectl get pods -n sna
   ```

5. **Lancer les tests** :
   ```powershell
   .\scripts\test.ps1
   ```

## Documentation
Consultez [docs/EXPLICATION.md](docs/EXPLICATION.md) pour les détails techniques détaillés des 10 tâches réalisées.
