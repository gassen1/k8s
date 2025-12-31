# Guide de Test Manuel - Projet SNA

Ce guide vous permet de vérifier manuellement que toutes les exigences du mini-projet sont respectées.

---

## Étape 1 : Vérification Globale de l'Infrastructure
**Objectif :** S'assurer que tous les composants sont déployés.

1.  **Commande :**
    ```powershell
    kubectl get all -n sna
    ```
2.  **Résultat attendu :**
    *   Tous les pods (7 au total : 1 sites, 3 artefacts, 2 fouilles, 1 reservations, 1 postgres) sont en état `Running`.
    *   Services `sites`, `artefacts`, `fouilles`, `reservations` et `postgres` sont listés.

---

## Étape 2 : Accès Externe & Configuration (Réservations)
**Objectif :** Tester le NodePort, le ConfigMap et le Secret.

1.  **Commande (pour ouvrir le tunnel sur Windows) :**
    ```powershell
    minikube service reservations -n sna
    ```
2.  **Action :** Le navigateur s'ouvre. Si non, copiez l'URL affichée (ex: `http://127.0.0.1:xxxxx`).
3.  **Résultat attendu (Page d'accueil) :**
    *   Le JSON affiche `"pricing_adult": "15 TND"`. (Preuve du **ConfigMap**)
4.  **Action :** Allez à l'URL `/reservations` (ex: `http://127.0.0.1:xxxxx/reservations`).
5.  **Résultat attendu :**
    *   Le JSON affiche `"connected_to_db_as": "admin"`. (Preuve du **Secret**)

---

## Étape 3 : Haute Disponibilité (Artefacts)
**Objectif :** Vérifier que Kubernetes maintient 3 répliques.

1.  **Commande :**
    ```powershell
    kubectl get pods -n sna -l app=artefacts
    ```
2.  **Résultat attendu :** 3 pods listés.
3.  **Action (Simulation de panne) :** Supprimez un pod au hasard.
    ```powershell
    kubectl delete pod <NOM_D_UN_POD_ARTEFACTS> -n sna
    ```
4.  **Résultat attendu :** Tapez `kubectl get pods -n sna` immédiatement. Un nouveau pod doit être en cours de création (`Pending` ou `ContainerCreating`) pour remplacer celui supprimé.

---

## Étape 4 : Persistance des Données (Sites)
**Objectif :** Vérifier que les données survivent au redémarrage d'un pod.

1.  **Lancer un tunnel temporaire :**
    ```powershell
    kubectl port-forward svc/sites 8081:80 -n sna
    ```
2.  **Ajouter un site (Ouvrez un autre terminal) :**
    ```powershell
    Invoke-RestMethod -Method Post -Uri "http://localhost:8081/sites?name=Carthage&location=Tunis"
    ```
3.  **Supprimer le pod Sites :**
    ```powershell
    kubectl delete pod -l app=sites -n sna
    ```
4.  **Vérifier après redémarrage :** (Relancez le port-forward si nécessaire)
    ```powershell
    Invoke-RestMethod -Uri "http://localhost:8081/sites"
    ```
5.  **Résultat attendu :** Le site "Carthage" est toujours présent dans la liste. (Preuve du **PV/PVC**)

---

## Étape 5 : RBAC (Sécurité)
**Objectif :** Vérifier que les permissions sont restreintes.

1.  **Commande :** Tester si le ServiceAccount peut lister les pods.
    ```powershell
    kubectl auth can-i list pods --as=system:serviceaccount:sna:sna-reader-sa -n sna
    ```
2.  **Résultat attendu :** `yes`.
3.  **Commande :** Tester si le ServiceAccount peut supprimer un pod (non autorisé).
    ```powershell
    kubectl auth can-i delete pods --as=system:serviceaccount:sna:sna-reader-sa -n sna
    ```
4.  **Résultat attendu :** `no`.

---

## Étape 6 : Stratégie de Mise à Jour (Fouilles)
**Objectif :** Vérifier la configuration RollingUpdate.

1.  **Commande :**
    ```powershell
    kubectl describe deployment fouilles -n sna
    ```
2.  **Résultat attendu :** Dans la section `StrategyType`, on doit lire `RollingUpdate` avec `1 max surge, 0 max unavailable`.

---

## Étape 7 : Monitoring
**Objectif :** Voir la consommation des ressources.

1.  **Commande :**
    ```powershell
    kubectl top pods -n sna
    ```
2.  **Résultat attendu :** Un tableau s'affiche montrant le CPU (m) et la MEMORY (Mi) consommés par chaque pod. (Note: peut prendre 1-2 min à s'afficher après le déploiement).

---

## Étape 8 : Sauvegarde (Backup Job)
**Objectif :** Tester l'exécution d'un Job ponctuel.

1.  **Action :** Recréer le job (s'il s'est déjà terminé précédemment).
    ```powershell
    kubectl delete job db-backup -n sna
    kubectl apply -f k8s/20-backup-job.yaml
    ```
2.  **Vérifier les logs :**
    ```powershell
    kubectl logs -l job-name=db-backup -n sna
    ```
3.  **Résultat attendu :** Les logs ne doivent pas contenir d'erreur. Si vous entrez dans le pod postgres, vous trouverez un fichier `.sql` dans `/backup`.
