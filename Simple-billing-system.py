GST_RATE = 0.05

products = {
    "rice": 50,
    "sugar": 40,
    "oil": 120
}


def show_products():
    print("\nAvailable Products")
    print("------------------")

    for name, price in products.items():
        print(f"{name.title():<10} Rs. {price}")


def add_item(cart):
    product_name = input("Enter product name: ").strip().lower()

    if product_name not in products:
        print("Invalid product.")
        print("Available products are: Rice, Sugar, Oil")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity < 1:
            print("Quantity must be at least 1.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    cart.append({
        "product": product_name,
        "quantity": quantity,
        "price": products[product_name]
    })

    print("Item added successfully.")


def calculate_bill(cart):
    subtotal = 0

    for item in cart:
        item_total = item["price"] * item["quantity"]
        subtotal += item_total

    gst = subtotal * GST_RATE
    grand_total = subtotal + gst

    return subtotal, gst, grand_total


def display_bill(cart):
    subtotal, gst, grand_total = calculate_bill(cart)

    print("\n" + "=" * 50)
    print("                 BILL")
    print("=" * 50)
    print(f"{'Product':<15}{'Qty':<10}{'Price':<10}{'Total'}")
    print("-" * 50)

    for item in cart:
        total = item["price"] * item["quantity"]

        print(
            f"{item['product'].title():<15}"
            f"{item['quantity']:<10}"
            f"Rs. {item['price']:<6}"
            f"Rs. {total}"
        )

    print("-" * 50)
    print(f"{'Subtotal:':<35}Rs. {subtotal:.2f}")
    print(f"{'GST 5%:':<35}Rs. {gst:.2f}")
    print(f"{'Grand Total:':<35}Rs. {grand_total:.2f}")
    print("=" * 50)

    return subtotal, gst, grand_total


def save_bill(cart):
    subtotal, gst, grand_total = calculate_bill(cart)

    with open("bill.txt", "w") as file:
        file.write("=" * 50 + "\n")
        file.write("                 BILL\n")
        file.write("=" * 50 + "\n")
        file.write(
            f"{'Product':<15}{'Qty':<10}"
            f"{'Price':<10}{'Total'}\n"
        )
        file.write("-" * 50 + "\n")

        for item in cart:
            total = item["price"] * item["quantity"]

            file.write(
                f"{item['product'].title():<15}"
                f"{item['quantity']:<10}"
                f"Rs. {item['price']:<6}"
                f"Rs. {total}\n"
            )

        file.write("-" * 50 + "\n")
        file.write(f"{'Subtotal:':<35}Rs. {subtotal:.2f}\n")
        file.write(f"{'GST 5%:':<35}Rs. {gst:.2f}\n")
        file.write(f"{'Grand Total:':<35}Rs. {grand_total:.2f}\n")
        file.write("=" * 50 + "\n")

    print("\nBill saved successfully in bill.txt")


def main():
    cart = []

    while True:
        print("\nSimple Billing System")
        print("---------------------")
        print("1. Show products")
        print("2. Add item")
        print("3. Generate bill")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            show_products()

        elif choice == "2":
            add_item(cart)

        elif choice == "3":
            if len(cart) == 0:
                print("No items added yet.")
            else:
                display_bill(cart)
                save_bill(cart)

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()