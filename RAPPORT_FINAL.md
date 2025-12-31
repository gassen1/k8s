# Rapport de Projet Kubernetes : Système Numérique Archéologique (SNA)

Ce document récapitule les réponses aux 10 tâches du mini-projet, les fichiers associés, ainsi que les méthodes de test et les résultats attendus.

---

## 1. Architecture Applicative
**Réponse :** L'architecture est basée sur des microservices FastAPI. Chaque module est isolé dans un **Deployment** et exposé par un **Service**.
- **Fichiers :** `k8s/10-sites.yaml`, `k8s/11-artefacts.yaml`, `k8s/12-fouilles.yaml`, `k8s/13-reservations.yaml`.
- **Test :** `kubectl get all -n sna`
- **Résultat attendu :** Liste de 7 pods en état `Running` et services correspondants créés.

## 2. Gestion des Sites et Persistance
**Réponse :** Utilisation de **PersistentVolume (PV)** et **PersistentVolumeClaim (PVC)**. Le stockage est monté sur `/data` dans le conteneur.
- **Fichiers :** `k8s/02-pvc-pv.yaml`, `k8s/10-sites.yaml`.
- **Test :**
  1. Créer un site : `Invoke-RestMethod -Method Post -Uri "http://localhost:8081/sites?name=Carthage&location=Tunis"`
  2. Supprimer le pod : `kubectl delete pod -l app=sites -n sna`
  3. Vérifier : `Invoke-RestMethod -Uri "http://localhost:8081/sites"`
- **Résultat attendu :** Le site "Carthage" est toujours présent après le redémarrage du pod.

## 3. Accès Externe (Réservations)
**Réponse :** Mise en place d'un service de type **NodePort** (port 30080). C'est le choix optimal pour un accès local via Minikube.
- **Fichier :** `k8s/13-reservations.yaml`.
- **Test :** `minikube service reservations -n sna --url`
- **Résultat attendu :** Une URL accessible (ex: `http://127.0.0.1:xxxxx`) qui affiche les informations du module.

## 4. Haute Disponibilité (Artefacts)
**Réponse :** Configuration de `replicas: 3`. Les **Labels** et **Selectors** permettent de lier le Service aux 3 pods de manière dynamique.
- **Fichier :** `k8s/11-artefacts.yaml`.
- **Test :** `kubectl get pods -n sna -l app=artefacts`
- **Résultat attendu :** 3 pods distincts sont affichés et le trafic est réparti entre eux.

## 5. RollingUpdate (Fouilles)
**Réponse :** Définition d'une politique de mise à jour progressive. Kubernetes remplace les pods un par un sans interruption de service.
- **Fichier :** `k8s/12-fouilles.yaml`.
- **Test :** `kubectl describe deployment fouilles -n sna`
- **Résultat attendu :** Section `StrategyType: RollingUpdate` avec `1 max surge, 0 max unavailable`.

## 6. Configuration (ConfigMap)
**Réponse :** Stockage des tarifs dans un **ConfigMap**. Les valeurs sont injectées en tant que variables d'environnement dans le pod.
- **Fichiers :** `k8s/04-configmap.yaml`, `k8s/13-reservations.yaml`.
- **Test :** Accéder à l'URL racine du module réservations.
- **Résultat attendu :** Affichage de `"pricing_adult": "15 TND"`.

## 7. Sécurité RBAC
**Réponse :** Création d'un **ServiceAccount**, d'un **Role** (lecture seule) et d'un **RoleBinding**.
- **Fichier :** `k8s/05-rbac.yaml`.
- **Test :** `kubectl auth can-i delete pods --as=system:serviceaccount:sna:sna-reader-sa -n sna`
- **Résultat attendu :** La réponse doit être `no`.

## 8. Secrets (Base de données)
**Réponse :** Utilisation d'un **Secret** pour stocker les identifiants PostgreSQL. Injectés de manière sécurisée dans les pods.
- **Fichiers :** `k8s/03-secrets.yaml`, `k8s/01-postgres.yaml`, `k8s/13-reservations.yaml`.
- **Test :** `http://<URL_RESERVATIONS>/reservations`
- **Résultat attendu :** Affichage de `"connected_to_db_as": "admin"`.

## 9. Monitoring
**Réponse :** Utilisation de l'outil natif **metrics-server** pour surveiller les ressources.
- **Test :** `kubectl top pods -n sna`
- **Résultat attendu :** Tableau affichant la consommation CPU et Mémoire en temps réel de chaque pod.

## 10. Sauvegarde et Restauration
**Réponse :** Stratégie de backup via un **Job Kubernetes** effectuant un `pg_dump` vers un volume persistant.
- **Fichier :** `k8s/20-backup-job.yaml`.
- **Test :** `kubectl logs job/db-backup -n sna`
- **Résultat attendu :** Confirmation du succès de l'export SQL dans `/backup`.
