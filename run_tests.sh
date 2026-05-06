
echo "  1. Construction des images..."
docker compose build

echo " 2. Lancement des services..."
docker compose up -d

echo " 3. Attente des services (Healthchecks)..."
sleep 20

echo " 4. Exécution des tests Pytest..."

docker compose exec api pytest -v tests/

echo " 5. Arrêt du système..."
docker compose down