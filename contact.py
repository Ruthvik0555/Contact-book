contacts = {}

def add_contact():
    name = input("Enter name: ")
    phone_number = input("Enter phone number (10 digits): ")

    if len(phone_number) != 10 and phone_number.isdigit():
        print("Invalid phone number. Please enter a 10-digit number.")
        return

    contacts[name] = phone_number
    print("Contact added successfully!")


def search_contact():
    name_to_search = input("Enter name to search (case-insensitive): ").lower()
    for name, phone_number in contacts.items():
        if name.lower() == name_to_search:
            print(f"Phone number: {phone_number}")
            return
    print("Contact not found.")

def display_contacts():
    if not contacts:
        print("No contacts found.")
    else:
        for name, phone_number in contacts.items():
            print(f"Name: {name}, Phone Number: {phone_number}")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")

while True:
    print("\nContact Book Menu:")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Display Contacts")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        search_contact()
    elif choice == '3':
        display_contacts()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        break
    else:
        print("Invalid choice. Please try again.")