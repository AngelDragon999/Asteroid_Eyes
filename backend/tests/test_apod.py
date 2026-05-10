from fastapi.testclient import TestClient
from src.main import app
from src.routes.apod import get_fetcher

client = TestClient(app)

def fake_fetcher(url, params):

    class FakeResponseForImage:

        def json(self):
            return {
                "mocked": True,
                "data": [
                    {
                        "title": "Title_Image_of_Day",
                        "url": "https://myBeautifulPicOfBlondAstheroid.jpg/"
                    }
                ]
            }
    
    return FakeResponseForImage()

def override_fetcher():
    return fake_fetcher


def test_fetch_astheroid_image_of_day():

    app.dependency_overrides = {}
    app.dependency_overrides[get_fetcher] = override_fetcher

    response = client.get(
        "/apod?date=2026-05-10"
    )

    assert response.status_code == 200

    image = response.json()

    assert image["mocked"] is True
    assert image["data"][0]["title"] == "Title_Image_of_Day"
    assert image["data"][0]["url"] == "https://myBeautifulPicOfBlondAstheroid.jpg/"