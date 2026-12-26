from shop import Product, load_products, save_products, read_json


class Admin:
    def login(self):
        admin_data = read_json("admin.json", None)
        if admin_data is None:
            print("Error: admin.json file not found!")
            return False

        username = input("Enter admin username: ").strip()
        password = input("Enter admin password: ").strip()

        if username == admin_data["username"] and password == admin_data["password"]:
            print("Login successful!")
            return True
        else:
            print("Wrong username or password!")
            return False

    def show_products(self):
        products = load_products()
        if len(products) == 0:
            print("No products available!")
            return

        print("\nID    Name            Price        Quantity")
        print("---------------------------------------------")
        for p in products:
            print(f"{p.id:<5} {p.name:<15} {p.price:<12} {p.quantity}")

    def add_product(self):
        name = input("Enter product name: ").strip()
        if name == "":
            print("Product name cannot be empty!")
            return

        try:
            price = int(input("Enter product price: "))
        except ValueError:
            print("Price must be a number!")
            return

        if price <= 0:
            print("Price must be greater than 0!")
            return

        try:
            quantity = int(input("Enter product quantity: "))
        except ValueError:
            print("Quantity must be a number!")
            return

        if quantity < 0:
            print("Quantity cannot be negative!")
            return

        products = load_products()

        max_id = 0
        for p in products:
            if p.id > max_id:
                max_id = p.id
        new_id = max_id + 1

        new_product = Product(new_id, name, price, quantity)
        products.append(new_product)
        save_products(products)
        print("Product added successfully!")

    def delete_product(self):
        products = load_products()
        if len(products) == 0:
            print("No products to delete!")
            return

        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Please enter a valid number!")
            return

        found = False
        for p in products:
            if p.id == product_id:
                products.remove(p)
                found = True
                break

        if found:
            save_products(products)
            print("Product deleted successfully!")
        else:
            print("Product not found!")

    def update_product(self):
        products = load_products()
        if len(products) == 0:
            print("No products to update!")
            return

        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Please enter a valid number!")
            return

        target = None
        for p in products:
            if p.id == product_id:
                target = p
                break

        if target is None:
            print("Product not found!")
            return

        while True:
            print("\n1. Update Name")
            print("2. Update Price")
            print("3. Update Quantity")
            print("0. Back")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                new_name = input("Enter new name: ").strip()
                if new_name == "":
                    print("Name cannot be empty!")
                else:
                    target.name = new_name
                    save_products(products)
                    print("Name updated successfully!")

            elif choice == "2":
                try:
                    new_price = int(input("Enter new price: "))
                    if new_price <= 0:
                        print("Price must be greater than 0!")
                    else:
                        target.price = new_price
                        save_products(products)
                        print("Price updated successfully!")
                except ValueError:
                    print("Price must be a number!")

            elif choice == "3":
                try:
                    new_qty = int(input("Enter new quantity: "))
                    if new_qty < 0:
                        print("Quantity cannot be negative!")
                    else:
                        target.quantity = new_qty
                        save_products(products)
                        print("Quantity updated successfully!")
                except ValueError:
                    print("Quantity must be a number!")

            elif choice == "0":
                break
            else:
                print("Invalid choice!")

    def show_users(self):
        users = read_json("users.json", [])
        print("\n========================")
        print("Registered Users")
        print("========================")

        if len(users) == 0:
            print("No users registered yet!")
            return

        for user in users:
            print(user["username"])

    def show_purchases(self):
        orders = read_json("orders.json", [])
        print("\n========================")
        print("Purchase History")
        print("========================")

        if len(orders) == 0:
            print("No purchases yet!")
            return

        for order in orders:
            for item in order["products"]:
                item_total = item["price"] * item["quantity"]
                print("Username:", order["username"])
                print("Product:", item["name"])
                print("Quantity:", item["quantity"])
                print("Total:", item_total)
                print("------------------------")

    def menu(self):
        while True:
            print("\n========================")
            print("Admin Panel")
            print("========================")
            print("1. Show Products")
            print("2. Add Product")
            print("3. Delete Product")
            print("4. Update Product")
            print("5. Show Users")
            print("6. Show Purchases")
            print("0. Logout")
            print("========================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.show_products()
            elif choice == "2":
                self.add_product()
            elif choice == "3":
                self.delete_product()
            elif choice == "4":
                self.update_product()
            elif choice == "5":
                self.show_users()
            elif choice == "6":
                self.show_purchases()
            elif choice == "0":
                print("Logged out!")
                break
            else:
                print("Invalid choice! Please try again.")
