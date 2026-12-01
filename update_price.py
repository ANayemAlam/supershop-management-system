from data_store import find_product, DEFAULT_MESSAGE

# FUNCTION: Update product price
def update_price():
    product_id = input("Enter product ID: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    try:
        price = float(input("Enter New product (Greater than zero): "))

        if not 0 <= price:
            print("price must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    product["price"] = price
    print("Price updated successfully!")
