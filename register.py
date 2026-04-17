# ---------------- REGISTER ----------------
def register():
    print("\n--- Register ---")
    username = input("Create Username: ")
    password = input("Create Password: ")

    with open(USER_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([username, password])

    print("Registration Successful!")