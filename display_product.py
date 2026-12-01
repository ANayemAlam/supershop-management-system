
from data_store import product_dic,get_product_identity,DEFAULT_MESSAGE

# FUNCTION: Display all products
def display_product():
    if not product_dic:
        print("No product records available.")
        return

    print("\n========== Products LIST ==========")

    for product in product_dic:
        identity = get_product_identity(product)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"Brand: "
            f"{product.get('brand', DEFAULT_MESSAGE)} | "
            f"size: {identity[1]} | "
            f"color: {identity[1]} | "
            f"price: {product.get('price', DEFAULT_MESSAGE)}"

        )


