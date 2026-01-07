# Task 5: Contact Book Application

contacts = {}

def show_menu():
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contacts[name] = {
            "Phone": phone,
            "Email": email,
            "Address": address
        }
        print("Contact added successfully.")

    elif choice == "2":
        if not contacts:
            print("No contacts available.")
        else:
            print("\n--- Contact List ---")
            for name, details in contacts.items():
                print(f"Name: {name}, Phone: {details['Phone']}")

    elif choice == "3":
        search_name = input("Enter name to search: ")
        if search_name in contacts:
            details = contacts[search_name]
            print("\nContact Details:")
            print("Name:", search_name)
            print("Phone:", details["Phone"])
            print("Email:", details["Email"])
            print("Address:", details["Address"])
        else:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter name to update: ")
        if name in contacts:
            print("Leave field empty to keep current value.")
            phone = input("Enter new phone: ")
            email = input("Enter new email: ")
            address = input("Enter new address: ")

            if phone:
                contacts[name]["Phone"] = phone
            if email:
                contacts[name]["Email"] = email
            if address:
                contacts[name]["Address"] = address

            print("Contact updated successfully.")
        else:
            print("Contact not found.")

    elif choice == "5":
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    elif choice == "6":
        print("Exiting Contact Book. Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")
