# API Gateway

The **API Gateway** is the central entry point for the SupplyChain Platform. It routes requests to the appropriate microservices (auth, inventory, order, product, backend) and provides a unified API interface for clients.

## Technology Stack

- **Framework**: FastAPI (Python)
- **Server**: Uvicorn
- **API Specification**: OpenAPI (Swagger & ReDoc)
- **Dependencies**: See `requirements.txt`

## Project Structure

```
api-gateway/
├── main.py              # FastAPI application with routes
├── requirements.txt     # Python dependencies
├── .git/               # Git repository
├── .gitignore          # Git ignore rules
└── .venv/             # Virtual environment (optional)
```

## Installation

### Prerequisites

- Python 3.10 or higher
- `pip` package manager

### Virtual Environment Activation

```bash
# Create a virtual environment
python3 -m venv .venv

# Activate on Linux/macOS
source .venv/bin/activate

# Activate on Windows
.venv\Scripts\activate
```

### Dependency Installation

```bash
# Activate virtual environment first
source .venv/bin/activate

# Install dependencies from requirements.txt
pip install -r requirements.txt
```

## Startup Command

```bash
# Activate virtual environment first
source .venv/bin/activate

# Start the server
uvicorn main:app --host 0.0.0.0 --port 8000
```

The gateway will be available at `http://localhost:8000`.

## Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Welcome message |
| `GET` | `/health` | Health check |

### Example Responses

**GET `/`**

```json
{
  "message": "Welcome to Supply Chain Platform",
  "status": "running"
}
```

**GET `/health`**

```json
{
  "status": "healthy",
  "service": "api-gateway"
}
```

## Swagger & ReDoc Documentation

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

These auto-generated documentation pages provide interactive testing and schema exploration of all available endpoints.