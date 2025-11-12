#!/bin/bash
echo "=== Docker Service Status ==="
sudo systemctl status docker | grep Active

echo -e "\n=== Running Containers ==="
docker ps

echo -e "\n=== All Containers ==="
docker ps -a

echo -e "\n=== PostgreSQL Containers ==="
docker ps -a | grep postgres

echo -e "\n=== Docker Images ==="
docker images | grep postgres

echo -e "\n=== Docker Compose Status ==="
cd ~/Personal/DevServ-Containers/Postgres/
docker-compose -f docker-compose-postgresql.yaml ps