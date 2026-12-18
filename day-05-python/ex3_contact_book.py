def add_contact(contacts):
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    print(f"Saved {name}.")


def search_contact(contacts):
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print("Not found.")


def show_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts saved yet.")
    else:
        print("--- CONTACTS ---")
        for name, phone in contacts.items():
            print(f"{name}: {phone}")


contacts = {}

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add contact")
    print("2. Search contact")
    print("3. View all contacts")
    print("4. Exit")

    choice = input("Choose (1-4): ")

    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        search_contact(contacts)
    elif choice == "3":
        show_contacts(contacts)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
