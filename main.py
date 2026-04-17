import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

FILE = "grievances.csv"
USER_FILE = "users.csv"

# ---------------- REGISTER ----------------
def register():
    print("\n--- Register ---")
    username = input("Create Username: ")
    password = input("Create Password: ")

    with open(USER_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([username, password])

    print("Registration Successful!")

# ---------------- LOGIN ----------------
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

# ---------------- GENERATE ID ----------------
def generate_id():
    try:
        with open(FILE, "r") as f:
            return sum(1 for _ in f)
    except:
        return 1

# ---------------- CATEGORY SELECTION ----------------
def select_category():
    categories = ["Academic", "Examination", "Hostel", "Transport", "Administration", "Others"]

    print("\nSelect Category:")
    for i, cat in enumerate(categories, 1):
        print(i, ".", cat)

    choice = int(input("Enter choice: "))
    return categories[choice - 1]

# ---------------- ADD GRIEVANCE ----------------
def add_grievance():
    print("\n--- Submit Grievance ---")

    name = input("Enter Name: ")
    reg = input("Enter Reg No: ")
    dept = input("Enter Department: ")

    category = select_category()
    desc = input("Enter Description: ")
    date = input("Enter Date (YYYY-MM-DD): ")

    gid = generate_id()

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([gid, name, reg, dept, category, desc, "Submitted", date])

    print("Grievance Submitted! ID:", gid)

# ---------------- VIEW ----------------
def view_grievances():
    print("\n--- All Grievances ---")

    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print("ID:", row[0], "| Name:", row[1], "| Category:", row[4], "| Status:", row[6], "| Date:", row[7])
    except:
        print("No data found!")

# ---------------- SEARCH ----------------
def search_grievance():
    gid = input("Enter Grievance ID: ")

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == gid:
                print("\nFound:")
                print(row)
                return

    print("Grievance not found!")

# ---------------- DELETE ----------------
def delete_grievance():
    gid = input("Enter Grievance ID to delete: ")

    rows = []
    found = False

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] != gid:
                rows.append(row)
            else:
                found = True

    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    if found:
        print("Deleted Successfully!")
    else:
        print("ID not found!")

# ---------------- UPDATE ----------------
def update_status():
    gid = input("Enter Grievance ID: ")
    new_status = input("Enter New Status: ")

    rows = []

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == gid:
                row[6] = new_status
            rows.append(row)

    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print("Status Updated!")

# ---------------- ANALYSIS ----------------
def analyze():
    df = pd.read_csv(FILE, header=None)
    df.columns = ["ID","Name","Reg","Dept","Category","Desc","Status","Date"]

    print("\nCategory Count:\n", df["Category"].value_counts())
    print("\nStatus Count:\n", df["Status"].value_counts())

    times = np.array([2, 3, 4, 5])
    print("Average Resolution Time:", np.mean(times))

    print("Unique Categories:", set(df["Category"]))

# ---------------- VISUALIZATION ----------------
def show_graphs():
    df = pd.read_csv(FILE, header=None)
    df.columns = ["ID","Name","Reg","Dept","Category","Desc","Status","Date"]

    df["Category"].value_counts().plot(kind="bar")
    plt.title("Category Wise Grievances")
    plt.show()

    df["Status"].value_counts().plot(kind="pie", autopct="%1.1f%%")
    plt.title("Status Distribution")
    plt.show()

# ---------------- STUDENT MENU ----------------
def student_menu():
    while True:
        print("\n--- Student Menu ---")
        print("1. Add Grievance")
        print("2. View Grievances")
        print("3. Search by ID")
        print("4. Logout")

        ch = input("Choice: ")

        if ch == "1":
            add_grievance()
        elif ch == "2":
            view_grievances()
        elif ch == "3":
            search_grievance()
        else:
            break

# ---------------- ADMIN MENU ----------------
def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. View All")
        print("2. Update Status")
        print("3. Delete Grievance")
        print("4. Analyze")
        print("5. Graphs")
        print("6. Logout")

        ch = input("Choice: ")

        if ch == "1":
            view_grievances()
        elif ch == "2":
            update_status()
        elif ch == "3":
            delete_grievance()
        elif ch == "4":
            analyze()
        elif ch == "5":
            show_graphs()
        else:
            break

# ---------------- MAIN ----------------
def main():
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        ch = input("Choice: ")

        if ch == "1":
            register()
        elif ch == "2":
            role = login()

            if role == "student":
                student_menu()
            elif role == "admin":
                admin_menu()
        else:
            break

if __name__ == "__main__":
    main()