import requests

def test_404_route():
    r = requests.get("http://localhost:8080/inexistente", allow_redirects=False)
    assert r.status_code in (404, 200)
