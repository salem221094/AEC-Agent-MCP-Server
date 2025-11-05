# AEC-Agent-MCP

AEC-Agent-MCP is a Multi-Modal GraphRAG-based MCP Server using Python, FastAPI, and LlamaIndex.

## Project Overview

This project provides a production-ready application that exposes two RAG tools via a REST API:

-   A GraphRAG endpoint: `/query/relationships`
-   A Multi-Modal RAG endpoint: `/query/drawing-visuals`

## Features

-   **FastAPI Backend**: A robust and efficient API built with FastAPI.
-   **LlamaIndex Integration**: Leverages LlamaIndex for powerful GraphRAG and multi-modal RAG capabilities.
-   **API Key Authentication**: Secure endpoints using API key authentication.
-   **Structured Logging**: JSON-formatted logging for easy monitoring and analysis.
-   **Pydantic Configuration**: Type-safe configuration management.
-   **Docker and Podman Support**: Production-ready containerization with Docker and Podman.
-   **Comprehensive Testing**: Includes both unit and integration tests.

## Getting Started

### Prerequisites

-   Docker and Docker Compose
-   An OpenAI API key

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/AEC-Agent-MCP.git
    cd AEC-Agent-MCP
    ```

2.  **Run the application:**

    The `run.sh` script will handle the setup and launch of the application. It will:
    -   Create a `.env` file from the example if it doesn't exist.
    -   Prompt you for your OpenAI API key if it's not already set.
    -   Build and run the Docker containers.

    ```bash
    ./run.sh
    ```

3.  **Access the API:**

    The API will be available at `http://localhost:8000`. You can access the OpenAPI documentation at `http://localhost:8000/docs`.

## Usage

You can interact with the API using the provided Python SDK or any HTTP client.

### Using the Python SDK

The `sdk/client.py` provides a simple client for interacting with the API.

```python
from sdk.client import AECClient

client = AECClient(base_url="http://localhost:8000", api_key="your_secret_api_key_here")

# Health check
health = client.health_check()
print(f"Health check: {health}")

# Query relationships
relationships = client.query_relationships("What is the relationship between the structural columns and the foundation?")
print(f"Relationships: {relationships}")

# Query drawing visuals
visuals = client.query_drawing_visuals("What does the building component look like?")
print(f"Visuals: {visuals}")
```

### Using `curl`

You can also use `curl` to interact with the API:

```bash
# Health check
curl http://localhost:8000/health

# Query relationships
curl -X POST http://localhost:8000/query/relationships \\
    -H "Content-Type: application/json" \\
    -H "X-API-Key: your_secret_api_key_here" \\
    -d '{"query": "What is the relationship between the structural columns and the foundation?"}'

# Query drawing visuals
curl -X POST http://localhost:8000/query/drawing-visuals \\
    -H "Content-Type: application/json" \\
    -H "X-API-Key: your_secret_api_key_here" \\
    -d '{"query": "What does the building component look like?"}'
```
