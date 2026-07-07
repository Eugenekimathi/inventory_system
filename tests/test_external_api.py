import pytest 
from unittest.mock import patch
from inventory.external_api import fetch_product_by_barcode

@patch("inventory.external_api.requests.get")
def test_fetch_product_by_barcode(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "status":1,
        "product":{
            "brands":"MockBrand",
            "nutriments":{"energy-Kcal": 100}
        }
    }
    result = fetch_product_by_barcode("1234567890123")
    assert result["brand"] == "MockBrand"
    assert result["nutrients"]["energy-kcal"] == 100 
 