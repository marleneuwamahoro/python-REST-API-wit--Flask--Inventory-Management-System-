import requests

BASE_URL = "http://127.0.0.1:5000"


while True:

    print("\nInventory Management")

    print("1. View Inventory")
    print("2. Add Item")
    print("3. Search Product")
    print("4. Exit")

    choice = input("Choice: ")

    if choice == "1":

        response = requests.get(f"{BASE_URL}/inventory")

        print(response.json())

    elif choice == "2":

        product_name = input("Product name: ")
        brand = input("Brand: ")
        price = float(input("Price: "))
        stock = int(input("Stock: "))
        barcode = input("Barcode: ")

        requests.post(
            f"{BASE_URL}/inventory",
            json={
                "product_name": product_name,
                "brand": brand,
                "price": price,
                "stock": stock,
                "barcode": barcode
            }
        )

        print("Added.")

    elif choice == "3":

        barcode = input("Barcode: ")

        response = requests.get(f"{BASE_URL}/search/{barcode}")

        print(response.json())

    elif choice == "4":

        break