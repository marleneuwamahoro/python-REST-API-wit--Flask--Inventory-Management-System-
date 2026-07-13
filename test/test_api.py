from server.app import app

def test_get_inventory():
    response = app.test_client().get("/inventory")
    assert response.status_code == 200

def test_get_single_item():
    response = app.test_client().get("/inventory/1")
    assert response.status_code == 200

def test_create_item():
    response = app.test_client().post(
        "/inventory",
        json={
            "product_name": "Milk",
            "brand": "Silk",
            "price": 5,
            "stock": 10,
            "barcode": "111"
        }
    )
    assert response.status_code == 201

def test_update_item():
    response = app.test_client().patch(
        "/inventory/1",
        json={
            "price": 8.99,
            "stock": 30
        }
    )
    assert response.status_code == 200

def test_delete_item():
    response = app.test_client().delete("/inventory/2")
    assert response.status_code == 200

def test_search_route():
    response = app.test_client().get("/search/737628064502")
    assert response.status_code == 200