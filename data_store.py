# ==========================================
# PROJECT: Super Shop Management System
# Concepts: List, Tuple, Set, Dictionary, Function
# ==========================================

# LIST: Store multiple product records
product_dic = [
    {
        "id": "P101",
        "name": "Laptop",
        "brand": "HP",
        "size": "15.6 inch",
        "color": "silver",
        "price": 55000
    },
    {
        "id": "P102",
        "name": "Smartphone",
        "brand": "samsung",
        "size": "8.6 inch",
        "color": "Blue",
        "price": 30000
    },
    {
        "id": "P103",
        "name": "Keyboard",
        "brand": "logitech",
        "size": "12 inch",
        "color": "black",
        "price": 1500
    },
    {
        "id": "P104",
        "name": "Headphone",
        "brand": "sony",
        "size": "5 inch",
        "color": "White",
        "price": 2000
    },
    {
        "id": "P105",
        "name": "Monitor",
        "brand": "Dell",
        "size": "15.6 inch",
        "color": "off-White",
        "price": 8000
    }
    
]

# Fixed message for missing data
DEFAULT_MESSAGE = "Not found in data store"


# FUNCTION: Find product by ID
def find_product(product_id):
    for product in product_dic:
        if product["id"].lower() == product_id.lower():
            return product

    return None


# FUNCTION + TUPLE: Return fixed identity information
def get_product_identity(product):
    return (product["id"], product["name"])