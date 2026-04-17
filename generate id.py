def generate_id():
    try:
        with open(FILE, "r") as f:
            return sum(1 for _ in f)
    except:
        return 1