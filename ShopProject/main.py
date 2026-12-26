from admin import Admin
from user import User


def main():
    admin = Admin()
    user = User()

    while True:
        print("\n========================")
        print("Online Shop")
        print("========================")
        print("1. Admin")
        print("2. User")
        print("0. Exit")
        print("========================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            if admin.login():
                admin.menu()
        elif choice == "2":
            user.menu()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
