.PHONY: install run build docker-run clean test

install:
	pip install -r requirements.txt

run:
	python server.py

build:
	docker build -t llama-server .

docker-run:
	docker-compose up -d

docker-stop:
	docker-compose down

clean:
	docker system prune -f
	docker volume prune -f

test:
	curl -X POST http://localhost:8000/generate \
		-H "Content-Type: application/json" \
		-d '{"prompt": "What is Python?"}'

health:
	curl http://localhost:8000/health

logs:
	docker-compose logs -f