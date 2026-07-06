import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product"

def fetch_product_by_barcode(barcode):
    response = requests.get(f"{BASE_URL}/{barcode}.json")
    if response.status_code == 200:
        data = response.json()
        if data.get("status") == 1:
            product = data["product"]
            return {
                "brand": product.get("brands",""),
                "nutrients": product.get("nutriments",{})
            }
    return None    


