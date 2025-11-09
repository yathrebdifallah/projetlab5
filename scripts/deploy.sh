#!/bin/bash
set -e

DOCKER_USER="yathrebdifallah233"
IMAGE="$DOCKER_USER/miniappproject:latest"

echo "==> Construction de l'image Docker"
docker build -t $IMAGE ./app

echo "==> Envoi sur Docker Hub"
docker push $IMAGE

echo "==> Déploiement PostgreSQL"
kubectl apply -f k8s/db-deployment.yaml
kubectl apply -f k8s/db-service.yaml

echo "==> Attente de PostgreSQL (20 secondes)"
sleep 20

echo "==> Déploiement de l’application Flask"
kubectl apply -f k8s/web-deployment.yaml
kubectl apply -f k8s/web-service.yaml

echo "✅ Déploiement terminé !"
echo "Accède à ton app sur : http://<NODE-IP>:30007"
