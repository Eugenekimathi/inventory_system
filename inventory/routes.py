from flask import request
from flask_restful import Resource 
from .storage import get_all_items,get_item, add_item, update_item, delete_item
from .external_api import fetch_product_by_barcode

class InventoryList(Resource):
    def get(self):
        return get_all_items(), 200
    
    def post(self):
        data = request.get_json()
        product_details= {}

        if "barcode" in data:
            product_details = fetch_product_by_barcode(data["barcode"]) or {}
        new_item = {
            "id":len(get_all_items())+1,
            "name":data.get("name"),
            "barcode":data.get("barcode"),
            "price": data.get("price", 0.0),
            "stock": data.get("stock",0),
            "details":{}
        }
        return add_item(new_item), 201

class InventoryItem(Resource):
    def get (self, item_id):
        item = get_item(item_id)
        return (item, 200) if item else ({"error":"Item not found"}, 404)
    
    def patch (self,item_id):
        updates = request.get_json()
        item = update_item(item_id, updates)
        return (item, 200)if item else ({"error": "Item not found"}, 404)
    
    def delete(self, item_id):
        if get_item(item_id):
            delete_item(item_id)
            return {"message": "Item deleted"}, 200
        return {"error":"Item not found"}, 404
         