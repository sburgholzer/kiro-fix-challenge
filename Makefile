.PHONY: install test lint validate-cases generate-catalog up down check-docker check-case docker-shell

install:
	python -m pip install -e ".[dev]"

test: check-case check-docker
	docker compose run --rm --build lab python scripts/run_case.py --case $(CASE)

lint: check-docker
	docker compose run --rm --build lab ruff check .

validate-cases: check-docker
	docker compose run --rm --build lab python scripts/validate_case_metadata.py

generate-catalog: check-docker
	docker compose run --rm --build lab python scripts/generate_catalog.py

up:
	docker compose up -d

down:
	docker compose down

check-docker:
	@docker info > /dev/null 2>&1 || (echo "Docker is not running. Start Docker Desktop and try again." && exit 1)

check-case:
	@if [ -z "$(CASE)" ]; then \
		echo "Please provide CASE, example: make test CASE=BFL-0001"; \
		exit 1; \
	fi

docker-shell: check-docker
	docker compose run --rm --build lab bash
