def login():
    user = input("Username: ")
    pw = input("Password: ")

    if user == "admin" and pw == "1234":
        print("Logged in!")
    else:
        print("Wrong password.")

login()


def logout():
    choice = input("Log out? (y/n): ")

    if choice == "y":
        print("Logged out!")
    else:
        print("Still logged in.")

logout()
