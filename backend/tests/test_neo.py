# Import FastAPI test client for simulating HTTP requests
from fastapi.testclient import TestClient
from src.main import app
from src.routes.near_earth_objects import get_fetcher

# Create a test client that runs FastAPI in memory
client = TestClient(app)

# Create a fake replacement for requests.get(...)
# returning controlled mock data
def fake_fetcher(url, params):

    # Fake response object that mimics requests.Response
    class FakeResponse:

        # Simulate response.json()
        def json(self):
            return {
                "mocked": True,
                "data": [
                    {
                        "name": "Asteroide Bionda", 
                        "dangerous": False
                    }
                ]
            }

    return FakeResponse()

# Override the original dependency:
# get_fetcher() -> requests.get
def override_fetcher():
    return fake_fetcher


def test_fetch_neo():

    # Reset dependency overrides
    app.dependency_overrides = {}

    # Replace get_fetcher dependency with the fake one
    app.dependency_overrides[get_fetcher] = override_fetcher

    # Call endpoint using mocked dependency
    response = client.get(
        "/neo?start_date=2024-01-01&end_date=2024-01-02"
    )

    # Verify response status
    assert response.status_code == 200

    data = response.json()

    # Verify mocked data
    assert data["mocked"] is True
    assert data["data"][0]["name"] == "Asteroide Bionda"