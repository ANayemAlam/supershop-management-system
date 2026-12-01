from data_store import product_dic, find_product
# FUNCTION: Add a new product
def add_product():
    print("\n--- Add New Product ---")

    product_id = input("Enter Product ID: ").strip()

    if not product_id:
        print("Product ID cannot be empty.")
        return

    if find_product(product_id) is not None:
        print("This Product ID already exists!")
        return

    name = input("Enter Name: ").strip()
    brand = input("Enter brand: ").strip()
    color = input("Enter color: ").strip()
    size = input("Enter size in inch: ").strip()

    try:
        price = int(input("Enter Age: "))

        if price <= 0 :
            print("Invalid price.")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one product's information
    product = {
        "id": product_id,
        "name": name,
        "brand": brand,
        "size": size,
        "color": color,
        "price": price
    }

    # LIST: Add the dictionary to the list
    product_dic.append(product)

    print("product added successfully!")