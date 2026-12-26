import json


def read_json(filename, default_value):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        if default_value is not None:
            write_json(filename, default_value)
        return default_value
    except json.JSONDecodeError:
        print("Error: file is corrupted!")
        return default_value


def write_json(filename, data):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except Exception as e:
        print("Error saving file:", e)


class Product:
    def __init__(self, id, name, price, quantity):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity
        }


def load_products():
    data = read_json("products.json", [])
    products = []
    for item in data:
        p = Product(item["id"], item["name"], item["price"], item["quantity"])
        products.append(p)
    return products


def save_products(products):
    data = []
    for p in products:
        data.append(p.to_dict())
    write_json("products.json", data)


class Shop:
    def __init__(self, username):
        self.username = username
        self.cart = []

    def show_products(self):
        products = load_products()
        if len(products) == 0:
            print("No products available!")
            return

        print("\nID    Name            Price        Quantity")
        print("---------------------------------------------")
        for p in products:
            if p.quantity == 0:
                qty_text = "Out of Stock"
            else:
                qty_text = str(p.quantity)
            print(f"{p.id:<5} {p.name:<15} {p.price:<12} {qty_text}")

    def add_to_cart(self):
        products = load_products()
        if len(products) == 0:
            print("No products available!")
            return

        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Please enter a valid number!")
            return

        selected_product = None
        for p in products:
            if p.id == product_id:
                selected_product = p
                break

        if selected_product is None:
            print("Product not found!")
            return

        if selected_product.quantity == 0:
            print("This product is Out of Stock!")
            return

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Please enter a valid number!")
            return

        if quantity <= 0:
            print("Quantity must be greater than 0!")
            return

        in_cart_qty = 0
        for item in self.cart:
            if item["product_id"] == product_id:
                in_cart_qty = item["quantity"]
                break

        if in_cart_qty + quantity > selected_product.quantity:
            print("Not enough stock available!")
            return

        found_in_cart = False
        for item in self.cart:
            if item["product_id"] == product_id:
                item["quantity"] += quantity
                found_in_cart = True
                break

        if not found_in_cart:
            self.cart.append({
                "product_id": selected_product.id,
                "name": selected_product.name,
                "price": selected_product.price,
                "quantity": quantity
            })

        print("Product added to cart!")

    def show_cart(self):
        print("\n========================")
        print("Shopping Cart")
        print("========================")

        if len(self.cart) == 0:
            print("Your cart is empty!")
            return

        total_all = 0
        print("ID    Name            Qty    Total")
        print("----------------------------------------")
        for item in self.cart:
            item_total = item["price"] * item["quantity"]
            total_all += item_total
            print(f"{item['product_id']:<5} {item['name']:<15} {item['quantity']:<6} {item_total}")

        print("----------------------------------------")
        print("Total:", total_all)

    def remove_from_cart(self):
        if len(self.cart) == 0:
            print("Your cart is empty!")
            return

        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Please enter a valid number!")
            return

        found = False
        for item in self.cart:
            if item["product_id"] == product_id:
                self.cart.remove(item)
                found = True
                print("Product removed from cart!")
                break

        if not found:
            print("Product not found in cart!")

    def checkout(self):
        if len(self.cart) == 0:
            print("Your cart is empty!")
            return

        total_price = 0
        for item in self.cart:
            total_price += item["price"] * item["quantity"]

        print("\n========================")
        print("Checkout")
        print("========================")
        print("Total Price:", total_price)
        print()

        confirm = input("Confirm purchase? (y/n): ").strip().lower()

        if confirm == "n":
            print("Purchase cancelled!")
            return
        elif confirm != "y":
            print("Invalid choice! Purchase cancelled.")
            return

        # Check stock again before finalizing purchase
        products = load_products()
        for item in self.cart:
            found_product = None
            for p in products:
                if p.id == item["product_id"]:
                    found_product = p
                    break

            if found_product is None:
                print(f"Product '{item['name']}' is no longer available!")
                return

            if item["quantity"] > found_product.quantity:
                print(f"Not enough stock for '{found_product.name}'!")
                return

        # Reduce stock in products list
        for item in self.cart:
            for p in products:
                if p.id == item["product_id"]:
                    p.quantity -= item["quantity"]
                    break

        save_products(products)

        # Save order to orders.json
        orders = read_json("orders.json", [])
        new_order = {
            "username": self.username,
            "products": self.cart.copy(),
            "total": total_price
        }
        orders.append(new_order)
        write_json("orders.json", orders)

        self.cart.clear()
        print("Purchase completed successfully!")

    def purchase_history(self):
        orders = read_json("orders.json", [])
        print("\n========================")
        print("My Purchase History")
        print("========================")

        has_order = False
        for order in orders:
            if order["username"] == self.username:
                has_order = True
                for item in order["products"]:
                    item_total = item["price"] * item["quantity"]
                    print("Product:", item["name"])
                    print("Quantity:", item["quantity"])
                    print("Total:", item_total)
                    print("------------------------")

        if not has_order:
            print("You have no purchases yet!")

    def menu(self):
        while True:
            print("\n========================")
            print("Shop Menu")
            print("========================")
            print("1. Show Products")
            print("2. Add to Cart")
            print("3. Show Cart")
            print("4. Remove from Cart")
            print("5. Checkout")
            print("6. Purchase History")
            print("0. Logout")
            print("========================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.show_products()
            elif choice == "2":
                self.add_to_cart()
            elif choice == "3":
                self.show_cart()
            elif choice == "4":
                self.remove_from_cart()
            elif choice == "5":
                self.checkout()
            elif choice == "6":
                self.purchase_history()
            elif choice == "0":
                print("Logged out!")
                break
            else:
                print("Invalid choice! Please try again.")
