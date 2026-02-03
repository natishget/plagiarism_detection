docker logs -f plagirismassignment-backend-1

docker compose up -d --build

docker compose up -d backend

docker compose down -v

docker ps --format 'table {{.Names}}\t{{.Ports}}\t{{.Status}}'
