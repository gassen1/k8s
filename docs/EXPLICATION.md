# Documentation du Mini-Projet K8s : Système Numérique Archéologique (SNA)

Ce document explique les choix techniques et l'implémentation des tâches demandées pour le projet de gestion des sites archéologiques en Tunisie.

## 1. Architecture des Composants
L'application est composée de 4 microservices Python (FastAPI) et d'une base de données PostgreSQL.

| Composant | Objet K8s | Type Service | Rôle |
|-----------|-----------|--------------|------|
| **Gestion des Sites** | Deployment | ClusterIP | Gestion des données avec persistance PV/PVC. |
| **Artefacts** | Deployment | ClusterIP | Inventaire avec Haute Disponibilité (3 répliques). |
| **Fouilles** | Deployment | ClusterIP | Gestion des campagnes avec RollingUpdate. |
| **Réservations** | Deployment | **NodePort** | Point d'entrée externe, utilise ConfigMap et Secrets. |
| **PostgreSQL** | Deployment | ClusterIP | Base de données centrale persistante. |

## 2. Construction des Images
Les images sont construites localement dans l'environnement Docker de Minikube pour éviter d'utiliser un registre externe.
**Commande :** `.\scripts\build-minikube.ps1`

## 3. Déploiement
Le déploiement utilise des manifests YAML organisés par ordre de dépendance (Espace de noms -> PV -> Secrets -> Apps).
**Commande :** `.\scripts\deploy.ps1`

## 4. Détails des Implémentations (Tâches 1-10)

### Tâche 2 : Persistance (Sites)
Le module **Gestion des Sites** utilise un `PersistentVolumeClaim` (sites-pvc) monté sur `/data`. Cela garantit que si le pod redémarre, les fichiers JSON contenant les sites sont conservés.

### Tâche 3 : Service Externe (Réservations)
Le module est exposé via un service de type **NodePort** sur le port **30080**. C'est le choix idéal pour un accès local via l'IP de Minikube (`minikube ip`).

### Tâche 4 : Haute Disponibilité (Artefacts)
Le déploiement `artefacts` est configuré avec `replicas: 3`. Kubernetes répartit la charge entre les 3 instances. Les labels `app: artefacts` permettent au service de cibler les pods.

### Tâche 5 : Rolling Update (Fouilles)
La stratégie `RollingUpdate` est définie dans `12-fouilles.yaml`. 
- `maxSurge: 1` : Un pod supplémentaire est créé avant d'en supprimer un ancien.
- `maxUnavailable: 0` : Aucun pod n'est indisponible pendant la mise à jour.

### Tâche 6 : ConfigMap (Tarification)
Le ConfigMap `pricing-config` définit `PRICING_ADULT`. Cette valeur est injectée comme variable d'environnement dans le pod `reservations`.

### Tâche 7 : RBAC
Un `ServiceAccount` (sna-reader-sa) est associé à un `Role` limitant les actions à la lecture (`get`, `list`, `watch`) des pods et services dans le namespace `sna`.

### Tâche 8 : Secret (Database)
Le secret `db-credentials` stocke l'utilisateur et le mot de passe de PostgreSQL. Ils sont injectés dans le déploiement `postgres` et `reservations`.

### Tâche 9 : Monitoring
Le monitoring est activé via l'addon `metrics-server` de Minikube. On peut surveiller les ressources avec :
`kubectl top pods -n sna`

### Tâche 10 : Backup/Restore
Un `Job` Kubernetes (`20-backup-job.yaml`) exécute un `pg_dump` de la base de données vers le volume persistant. Pour restaurer, on utilise la commande `psql` avec le fichier généré.

## 5. Tests
Utilisez le script `.\scripts\test.ps1` pour valider les endpoints et la disponibilité des services.
