def login():
    user = input("Username: ")
    pw = input("Password: ")

    if user == "admin" and pw == "1234":
        print("Logged in!")
    else:
        print("Wrong password.")

login()
