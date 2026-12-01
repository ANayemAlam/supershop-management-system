
from data_store import product_dic

# FUNCTION: Generate report
def generate_report():
    if not product_dic:
        print("No records available for the report.")
        return

    total_price = sum(
        product.get("price", 0)
        for product in product_dic
    )

    average_price = total_price / len(product_dic)

    # SET: Count unique departments
    brand = {
        product["brand"]
        for product in product_dic
        if product.get("brand")
    }

    print("\n========== porduct REPORT ==========")
    print("Total porduct:", len(product_dic))
    print("Total Departments:", len(product))
    print(f"Average price: {average_price:.2f}")

    top_product = max(
        product_dic,
        key=lambda product: product.get("price", 0)
    )

    print("Top product:", top_product["name"])
    print("Top price:", top_product["price"])

