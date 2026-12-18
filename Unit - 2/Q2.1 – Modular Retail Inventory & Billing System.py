
# Name: Sohom Sarkar
# Roll No: RU-25-11440
# Unit: 2
# Question: 2.1

import math
import datetime

# Inventory using Nested Dictionary
inventory = {
    "P101": {"name": "Laptop", "price": 50000, "stock": 5, "category": "Electronics"},
    "P102": {"name": "Mouse", "price": 500, "stock": 20, "category": "Electronics"},
    "P103": {"name": "Chair", "price": 2000, "stock": 10, "category": "Furniture"},
    "P104": {"name": "Table", "price": 4000, "stock": 8, "category": "Furniture"},
    "P105": {"name": "Keyboard", "price": 1000, "stock": 15, "category": "Electronics"}
}

cart = []
categories = set()
promotional_items = {"Electronics", "Clothing"}

# Discount Function
def calculate_discount(amount):
    if amount >= 5000:
        return amount * 0.15
    elif amount >= 2000:
        return amount * 0.10
    else:
        return amount * 0.05

# GST Function
def calculate_gst(amount):
    return amount * 0.18

# Display Inventory
def display_inventory():
    print("\n------ STORE INVENTORY ------")
    for code, item in inventory.items():
        print(code, item["name"],
              "Price:", item["price"],
              "Stock:", item["stock"])

# Add Product
def add_to_cart():
    code = input("Enter Product Code: ").upper()

    if code in inventory:
        quantity = int(input("Enter Quantity: "))

        if 0 < quantity <= inventory[code]["stock"]:
            cart.append((code, quantity))
            inventory[code]["stock"] -= quantity
            categories.add(inventory[code]["category"])
            print("Product Added Successfully!")
        else:
            print("Insufficient Stock!")
    else:
        print("Product Not Found!")

# View Cart
def view_cart():
    print("\n------ SHOPPING CART ------")

    if not cart:
        print("Cart is Empty!")
        return

    for code, quantity in cart:
        print(inventory[code]["name"], "x", quantity)

    print("Unique Categories:", categories)
    print("Promotional Categories:", promotional_items)
    print("Common Categories:", categories & promotional_items)

# Generate Invoice
def generate_invoice():
    if not cart:
        print("Cart is Empty!")
        return

    total = 0

    print("\n========== INVOICE ==========")
    print("Date:", datetime.datetime.now())

    for code, quantity in cart:
        item = inventory[code]
        amount = item["price"] * quantity
        total += amount

        print(item["name"], "x", quantity, "=", amount)

    discount = calculate_discount(total)
    taxable_amount = total - discount
    gst = calculate_gst(taxable_amount)
    final_amount = taxable_amount + gst

    print("-----------------------------")
    print("Total Amount:", total)
    print("Discount:", discount)
    print("GST:", gst)
    print("Final Amount:", round(final_amount, 2))
    print("=============================")

# Main Menu
while True:

    print("\n===== RETAIL INVENTORY SYSTEM =====")
    print("1. Display Inventory")
    print("2. Add Product to Cart")
    print("3. View Cart")
    print("4. Generate Invoice")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        display_inventory()

    elif choice == "2":
        display_inventory()
        add_to_cart()

    elif choice == "3":
        view_cart()

    elif choice == "4":
        generate_invoice()

    elif choice == "5":
        print("Thank You for Shopping!")
        break

    else:
        print("Invalid Choice! Try Again.")
