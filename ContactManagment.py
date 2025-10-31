from colorama import Fore, Style, init, Back
import json

init(autoreset=True)

def load_user():
    try:
        with open("user.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return None

def save_user(user_data):
    with open("user.json", "w") as file:
        json.dump(user_data, file, indent=4)

def setup_user():
    print(Fore.CYAN + "\n=== First Time Setup ===")
    username = input("Create a username: ").strip()
    password = input("Create a password: ").strip()
    save_user({"username": username, "password": password})
    print(Fore.GREEN + "\nSetup complete! Please restart the program and log in.")
    exit()

def login_user():
    user_data = load_user()
    if not user_data:
        setup_user()
    print(Fore.CYAN + "\n=== Login ===")
    for attempt in range(3):
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        if username == user_data["username"] and password == user_data["password"]:
            print(Fore.GREEN + f"\nLogin successful! Welcome back, {username}!")
            return True
        else:
            print(Fore.RED + f"Invalid credentials! Attempts left: {2 - attempt}")
    print(Fore.RED + "\nToo many failed attempts. Exiting...")
    exit()

def load_contacts():
    try:
        with open("contacts.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_contacts(contacts):
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)

def add_contact(contacts):
    print(Fore.CYAN + "\n=== Add New Contact ===")
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()
    for c in contacts:
        if c['name'].lower() == name.lower() or c['phone'] == phone:
            print(Fore.RED + "Contact with this name or phone already exists!")
            return
    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address,
        "favorite": False
    })
    save_contacts(contacts)
    print(Fore.GREEN + "Contact added successfully!")

def view_contacts(contacts):
    print(Fore.YELLOW + "\n=== All Contacts ===")
    if not contacts:
        print(Fore.RED + "No contacts found.")
        return
    for i, c in enumerate(contacts, 1):
        fav = "⭐" if c.get("favorite", False) else ""
        print(f"{i}. {c['name']} {fav} - {c['phone']} - {c['email']} - {c['address']}")

def search_contact(contacts):
    search = input("Enter name or phone to search: ").strip().lower()
    results = [c for c in contacts if search in c['name'].lower() or search in c['phone']]
    if results:
        print(Fore.CYAN + f"\nFound {len(results)} result(s):")
        for c in results:
            fav = "⭐" if c.get("favorite", False) else ""
            print(f"{c['name']} {fav} - {c['phone']} - {c['email']} - {c['address']}")
    else:
        print(Fore.RED + "No contact found.")

def update_contact(contacts):
    name = input("Enter the name of contact to update: ").strip().lower()
    for c in contacts:
        if c['name'].lower() == name:
            print("Leave blank if you don’t want to change a value.")
            new_phone = input(f"New phone ({c['phone']}): ") or c['phone']
            new_email = input(f"New email ({c['email']}): ") or c['email']
            new_address = input(f"New address ({c['address']}): ") or c['address']
            c['phone'], c['email'], c['address'] = new_phone, new_email, new_address
            save_contacts(contacts)
            print(Fore.GREEN + "ontact updated successfully!")
            return
    print(Fore.RED + "Contact not found.")

def delete_contact(contacts):
    name = input("Enter the name of contact to delete: ").strip().lower()
    for c in contacts:
        if c['name'].lower() == name:
            confirm = input(Fore.RED + f"Are you sure you want to delete {c['name']}? (y/n): ")
            if confirm.lower() == "y":
                contacts.remove(c)
                save_contacts(contacts)
                print(Fore.GREEN + "Contact deleted successfully!")
            return
    print(Fore.RED + "Contact not found.")

def mark_favorite(contacts):
    name = input("Enter name to mark/unmark favorite: ").strip().lower()
    for c in contacts:
        if c['name'].lower() == name:
            c["favorite"] = not c.get("favorite", False)
            status = "marked as favorite" if c["favorite"] else "removed from favorites"
            print(Fore.GREEN + f"{c['name']} {status}")
            save_contacts(contacts)
            return
    print(Fore.RED + "Contact not found.")

def view_favorites(contacts):
    favs = [c for c in contacts if c.get("favorite", False)]
    print(Fore.YELLOW + "\n=== Favorite Contacts ===")
    if not favs:
        print(Fore.RED + "No favorite contacts found.")
        return
    for i, c in enumerate(favs, 1):
        print(f"{i}. {c['name']} - {c['phone']} - {c['email']} - {c['address']}")

def main():
    login_user()
    contacts = load_contacts()
    print(Fore.BLUE + "\n-------------- WELCOME TO CONTACT MANAGEMENT SYSTEM --------------")
    print("-------------- POWERED BY RACHIT HADA --------------")
    while True:
        print(Fore.MAGENTA + "\n=== Contact Book Menu ===")
        print(Fore.YELLOW + "1. Add Contact")
        print(Fore.YELLOW + "2. View Contacts")
        print(Fore.YELLOW + "3. Search Contact")
        print(Fore.YELLOW + "4. Update Contact")
        print(Fore.YELLOW + "5. Delete Contact")
        print(Fore.YELLOW + "6. Mark/Unmark Favorite")
        print(Fore.YELLOW + "7. View Favorite Contacts")
        print(Fore.RED + "8. Exit")
        choice = input(Fore.CYAN + "Choose an option (1-8): ")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            mark_favorite(contacts)
        elif choice == "7":
            view_favorites(contacts)
        elif choice == "8":
            print(Fore.GREEN + "Exiting... Goodbye!")
            break
        else:
            print(Fore.RED + "Invalid choice, please try again.")

if __name__ == "__main__":
    main()
