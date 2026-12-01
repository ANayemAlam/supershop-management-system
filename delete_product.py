
from data_store import find_product, DEFAULT_MESSAGE, product_dic
# FUNCTION: Delete product
def delete_product():
    product_id = input("Enter product ID to delete: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    product_dic.remove(product)
    print("Product deleted successfully!")
 