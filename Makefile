COMPOSE = docker compose -f infra/docker-compose.yml

.PHONY: up down lint test

up:
	$(COMPOSE) up -d

down:
	$(COMPOSE) down

lint:
	uv run ruff check .

test:
	uv run pytest