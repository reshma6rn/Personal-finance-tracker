from auth import register_user, login_user
from finance import finance_menu

while True:

    print("\n====================================")
    print("     PERSONAL FINANCE TRACKER")
    print("====================================")

    print("1. Register")
    print("2. Login")
    print("3. Exit")
    print("4. About")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        register_user()

    elif choice == "2":
        logged_in_user = login_user()

        if logged_in_user:
            finance_menu(logged_in_user)

    elif choice == "3":
        print("\n>>> Goodbye!")
        break

    elif choice == "4":
        print("\n>>> This application manages income, expenses and savings.")

    else:
        print("\n>>> Invalid choice! Please select 1, 2, 3 or 4.")

    if choice != "3":
        input("\nPress Enter to return to the menu...")









