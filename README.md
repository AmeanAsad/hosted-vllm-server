# Llama 3.2 3B vLLM Server

Simple Flask server running Llama 3.2 3B Instruct with vLLM.

## Quick Start

### Local Installation
```bash
pip install -r requirements.txt
python server.py
```

### Docker
```bash
make build
make docker-run
```

## Usage

### Generate Text
```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "What is machine learning?"}'
```

### Health Check
```bash
curl http://localhost:8000/health
```

## Commands

- `make install` - Install dependencies
- `make run` - Run server locally
- `make build` - Build Docker image
- `make docker-run` - Start with Docker Compose
- `make docker-stop` - Stop Docker containers
- `make test` - Test the API
- `make health` - Check server health
- `make logs` - View Docker logs

## Requirements

- NVIDIA GPU with CUDA
- 8GB+ GPU memory
- Docker with NVIDIA Container Toolkit (for Docker setup)

## API

### POST /generate
```json
{
  "prompt": "Your question here"
}
```

Response:
```json
{
  "response": "Generated text"
}
```

### GET /health
```json
{
  "status": "healthy"
}
```