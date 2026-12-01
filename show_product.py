from data_store import product_dic

# FUNCTION + SET: Show unique brands
def show_brand():
    if not product_dic:
        print("No brand available.")
        return

    # SET: Automatically removes duplicates
    brand = {
        product["brand"]
        for product in product_dic
        if product.get("brand")
    }

    print("\nUnique brand:")

    for brand in sorted(brand):
        print("-", brand)

