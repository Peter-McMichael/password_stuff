import json

password = "Griffin!1"

while True:
    # Load users
    try:
        with open("users.json", "r") as file:
            registered = json.load(file)
    except:
        registered = {}

    start = input("Returning or new user? (return, new, admin, exit): ")

    if start == "new":
        name = input("Name: ")
        email = input("Email: ")

        registered[name] = {
            "logins": 1,
            "email": email
        }

    elif start == "return":
        names = list(registered.keys())

        if not names:
            print("No users found.")
            continue

        for i, name in enumerate(names, start=1):
            print(f"{i}. {name}")

        try:
            choice = int(input("Choose your number: "))
            if 1 <= choice <= len(names):
                selected = names[choice - 1]

                registered[selected]["logins"] += 1
                print(f"Welcome back {selected}!")
                print(f"Total logins: {registered[selected]['logins']}")
                print(f"Email: {registered[selected]['email']}")
            else:
                print("Invalid choice.")
        except:
            print("Enter a valid number.")

    elif start == "admin":
        passAttempt = input("Password: ")
        if passAttempt == password:
            clear = input("Clear database? (y/n): ")
            if clear == "y":
                registered = {} #clear list
                with open("users.json", "w") as file:
                    json.dump({}, file) #clear json
                print("Clear successful.")
            else:
                print("Cancelled.")
        else:
            print("Wrong password.")

    elif start == "exit":
        break

    # Save users
    with open("users.json", "w") as file:
        json.dump(registered, file)
