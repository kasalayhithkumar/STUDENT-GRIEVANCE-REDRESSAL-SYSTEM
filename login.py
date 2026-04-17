def login():
    print("\n--- Login ---")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    try:
        with open(USER_FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0] == username and row[1] == password:
                    if username == "admin":
                        return "admin"
                    else:
                        return "student"
    except:
        print("No users found!")

    print("Invalid Login!")
    return None