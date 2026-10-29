.PHONY: all start build test lint docker run clean

all: build test

start:
	python main.py

build:
	cd frontend && npm run build
	cd backend && alembic upgrade head

test:
	pytest backend/tests ai-services/tests -v

lint:
	flake8 backend ai-services

docker:
	docker compose up -d

clean:
	rm -rf dist build *.egg-info .pytest_cache
