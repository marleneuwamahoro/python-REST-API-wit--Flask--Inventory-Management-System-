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

def test_cli_placeholder():
    assert True