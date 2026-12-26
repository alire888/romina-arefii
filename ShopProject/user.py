from shop import Shop, read_json, write_json


class User:
    def signup(self):
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        if username == "":
            print("Username cannot be empty!")
            return

        if password == "":
            print("Password cannot be empty!")
            return

        users = read_json("users.json", [])

        for user in users:
            if user["username"] == username:
                print("This username already exists!")
                return

        new_user = {
            "username": username,
            "password": password
        }
        users.append(new_user)
        write_json("users.json", users)
        print("Sign up successful!")

    def login(self):
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        users = read_json("users.json", [])

        for user in users:
            if user["username"] == username and user["password"] == password:
                print("Login successful!")
                return username

        print("Wrong username or password!")
        return None

    def menu(self):
        while True:
            print("\n========================")
            print("User Menu")
            print("========================")
            print("1. Login")
            print("2. Sign Up")
            print("0. Back")
            print("========================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                username = self.login()
                if username is not None:
                    shop = Shop(username)
                    shop.menu()
            elif choice == "2":
                self.signup()
            elif choice == "0":
                break
            else:
                print("Invalid choice! Please try again.")
