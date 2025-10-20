# Microservices: Orders + Inventory (Docker Compose)

A minimal two-service demo that shows how to wire Flask microservices together with Docker Compose, service health checks, and internal DNS.

## What this project demonstrates

- Containerized Flask services (inventory and orders)
- Docker Compose networking: call another service via its service name
- Health checks and depends_on: start order service only after inventory is healthy
- Environment-driven configuration: override default hosts/ports
- Local testing with curl and live logs

## Project layout

```
/ (this directory)
├─ docker-compose.yaml
├─ inventory/
│  ├─ app.py            # inventory service (GET/POST /inventory/<id>, GET /health)
│  └─ Dockerfile
└─ orders/
   ├─ app.py            # orders service (POST /orders -> calls inventory)
   └─ Dockerfile
```

## Prerequisites

- Docker Desktop (includes Docker Compose v2)

## Quick start

1) Build and start both services

```bash
docker compose up -d --build
```

2) Verify containers are healthy/running

```bash
docker compose ps
```

3) Sanity-check the inventory service

```bash
curl -sS http://localhost:5001/health
curl -sS http://localhost:5001/inventory/product_1
```

4) Place an order (orders -> inventory)

```bash
curl -sS -X POST http://localhost:5002/orders \
  -H 'Content-Type: application/json' \
  -d '{"product_id":"product_1","quantity":2}'
```

You should see a success message and the inventory for that product decrease accordingly.

## How it works

- The inventory service exposes:
  - GET /health
  - GET /inventory/<product_id>
  - POST /inventory/<product_id>  (to update quantity)
- The orders service exposes:
  - POST /orders  (consumes inventory by calling the inventory service internally)
- Internal DNS: within the Compose network, services reach each other by the service name from `docker-compose.yaml` (e.g., `inventory`).
- The orders service reads `INVENTORY_HOST` and `INVENTORY_PORT` from environment variables provided in `docker-compose.yaml`.

## Useful commands

```bash
# Follow logs
docker compose logs -f inventory
docker compose logs -f orders

# Open a shell inside a container
docker compose exec orders sh

# Rebuild after code changes
docker compose up -d --build

# Stop and remove containers, networks, and volumes
docker compose down -v
```

## Troubleshooting

- Name resolution error (orders → inventory):
  - Symptom: `Failed to resolve 'inventory_service'` or similar
  - Fix: Use the Compose service name `inventory` (provided via `INVENTORY_HOST=inventory` in compose). Start via `docker compose up` so containers share the same network.

- Parse error near `)` in your shell command:
  - Ensure parentheses are balanced or escape literal `)` when needed. Example: `echo "$(date)"` (not `echo $(date))`).

- Port already in use (5001/5002):
  - Stop the process using the port or change the host port mapping in `docker-compose.yaml`.

- 4xx/5xx from orders when placing an order:
  - Ensure the product exists in `inventory/app.py` (e.g., `product_1`).
  - Check logs: `docker compose logs -f orders inventory`.

## Next steps / extensions

- Persist inventory in a database
- Add timeouts/retries/circuit-breaking for the cross-service call
- Add tests and CI
- Add API documentation (OpenAPI)
