import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client 

def test_get_inventory(client):
    response = client.get("/inventory")
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)

def test_post_inventory(client):
    response = client.post("/inventory", json={
        "name":"Test Product",
        "barcode":"1111111111111",
        "price":5.0,
        "stock":10
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data ["name"] == "Test Product"

def test_patch_inventory(client):
    client.post("/inventory", json={"name": "PatchMe", "barcode":"222", "price":1.0, "stock":5})
    response = client.patch("/inventory/2", json={"price":2.0})
    assert response.status_code == 200
    assert response.get_json()["price"]== 2.0

def test_delete_inventory(client):
    client.post("/inventory", json={"name": "DeleteMe", "barcode": "333", "price": 1.0, "stock": 5})
    response = client.delete("/inventory/3")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Item deleted"                