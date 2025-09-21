import json

def test_get_workouts(client):
    resp = client.get("/workouts")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
