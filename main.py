from add_product import add_product
from search_product import search_product
from update_price import update_price
from delete_product import delete_product
from display_product import display_product
from show_product import show_brand
from generate_report import generate_report

print("ok")
# MAIN FUNCTION: Menu-driven program
def main():
    while True:
        print("\n" + "=" * 35)
        print("   Super Shop Management System  ")
        print("=" * 35)
        print("1. Add product")
        print("2. Search product")
        print("3. Update price")
        print("4. Delete product")
        print("5. Display All product")
        print("6. Show product")
        print("7. Generate Report")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            search_product()
        elif choice == "3":
            update_price()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            display_product()
        elif choice == "6":
            show_brand()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()