import requests
import json

class AECClient:
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.headers = {"X-API-Key": api_key, "Content-Type": "application/json"}

    def health_check(self) -> dict:
        """
        Performs a health check on the server.
        """
        response = requests.get(f"{self.base_url}/health")
        response.raise_for_status()
        return response.json()

    def query_relationships(self, query: str) -> dict:
        """
        Queries the relationships endpoint.
        """
        payload = {"query": query}
        response = requests.post(
            f"{self.base_url}/query/relationships",
            headers=self.headers,
            data=json.dumps(payload)
        )
        response.raise_for_status()
        return response.json()

    def query_drawing_visuals(self, query: str) -> dict:
        """
        Queries the drawing visuals endpoint.
        """
        payload = {"query": query}
        response = requests.post(
            f"{self.base_url}/query/drawing-visuals",
            headers=self.headers,
            data=json.dumps(payload)
        )
        response.raise_for_status()
        return response.json()

if __name__ == "__main__":
    # Example usage:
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
