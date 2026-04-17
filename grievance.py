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
