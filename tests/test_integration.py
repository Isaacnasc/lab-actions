import requests

def test_homepage_response():
    res = requests.get("http://localhost:8080")
    assert res.status_code == 200
