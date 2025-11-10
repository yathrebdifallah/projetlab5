# Mini App - K3s Lab

## Architecture
- Frontend: Flask app (formulaire + affichage)
- Backend: postgreSQL (mysql:8.0)
- Service web: NodePort (30007)
- Service DB: ClusterIP

## Prérequis
- k3s cluster up & kubectl configured
- docker (pour build/push)
- compte DockerHub (ou registre local)

## Déploiement (rapide)
1. Modifier `k8s/web-deployment.yaml` : remplacer `YOUR_DOCKER_USERNAME` par votre user OR run `scripts/deploy.sh` après docker login.
2. Build & push:
   ```bash
   docker login
   ./scripts/deploy.sh

