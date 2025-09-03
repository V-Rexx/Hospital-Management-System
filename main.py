class User:
    def __init__(self, user_id, name, email, phone, username, role):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.phone = phone
        self.username = username
        self.role = role

users = [
    User("P1", "Afsar", "a@gmail.com", "1111", "alicep", "Patient"),
    User("D1", "Nihar", "a@gmail.com", "1111", "alicep", "Doctor"),
    User("R1", "Abhinab", "a@gmail.com", "1111", "alicep", "Receptionist"),
    User("A1", "Wahid", "a@gmail.com", "1111", "alicep", "Administrator")
]

def authenticate():
    print("Login: Select user by number")
    for i, u in enumerate(users):
        print(f"{i}: {u.name} ({u.role})")
    choice = int(input("Choose: "))
    return users[choice]

def patient_menu():
    print("\nPatient Menu:")
    print("1. View Medical Reports")
    print("2. Download Medical Bills")

def doctor_menu():
    print("\nDoctor Menu:")
    print("1. View Assigned Patients")
    print("2. Prescribe Medicine")
    print("3. Manage Patient Records")

def receptionist_menu():
    print("\nReceptionist Menu:")
    print("1. Register Patient")
    print("2. Manage Appoinments")
    print("3. Manage Medical Bills")

def admin_menu():
    print("\nAministrator Menu:")
    print("1. Manage User Roles")
    print("2. Manage Accounts")
    print("3. Generate System Reports")

def main():
    user = authenticate()
    if user.role == "Patient":
        patient_menu()
    elif user.role == "Doctor":
        doctor_menu()
    elif user.role == "Receptionist":
        receptionist_menu()
    elif user.role == "Administrator":
        admin_menu()
    else:
        print("Unknown role!")

if __name__ == "__main__":
    main()