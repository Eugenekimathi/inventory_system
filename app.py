from flask import Flask
from flask_restful import Api
from inventory.routes import InventoryList, InventoryItem

app = Flask(__name__)
api = Api(app)

api.add_resource(InventoryList, "/inventory")
api.add_resource(InventoryItem, "/inventory/<int:item_id>")

if __name__ == "__main__":
    app.run(debug=True)