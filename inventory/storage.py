inventory = [
    {
        "id":1,
        "name":"Sample Product",
        "barcode":"1234567890123",
        "price": 10.99,
        "stock": 50,
        "details": {"brand":"Generic","nutrients":{}}
    }
]

def get_all_items():
    return inventory

def get_item(item_id):
    return next((item for item in inventory if item ["id"] == item_id), None)

def add_item(item):
    inventory.append(item)
    return item

def update_item(item_id,updates):
    item = get_item(item_id)
    if item:
        item.update(updates)
    return item
 
def delete_item(item_id):
    global inventory
    inventory = [item for item in inventory if item["id"] != item_id]
    return True   