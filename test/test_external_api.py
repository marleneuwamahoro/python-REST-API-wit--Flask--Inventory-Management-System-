from unittest.mock import patch
from server.api import fetch_product


@patch("server.api.requests.get")
def test_fetch_product(mock_get):

    mock_get.return_value.status_code = 200

    mock_get.return_value.json.return_value = {
        "status": 1
    }

    result = fetch_product("123")

    assert result["status"] == 1