from colorama import Fore, Style, init
import json

init(autoreset=True)

# ------------------------- Helper Functions -------------------------
def load_contacts():
    try:
        with open("contacts.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_contacts(contacts):
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)

# ------------------------- Core Functions -------------------------
def add_contact(contacts):
    print(Fore.LIGHTBLUE_EX + "\n✨ ADD NEW CONTACT ✨")
    name = input(Fore.WHITE + "👤 Name: ").strip()
    phone = input("📞 Phone: ").strip()
    email = input("✉️  Email: ").strip()
    address = input("🏠 Address: ").strip()

    # Check duplicate
    for c in contacts:
        if c['name'].lower() == name.lower() or c['phone'] == phone:
            print(Fore.RED + "\n⚠️  A contact with this name or phone number already exists!")
            return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })
    save_contacts(contacts)
    print(Fore.GREEN + "\n✅ Contact saved successfully!")

def view_contacts(contacts):
    print(Fore.LIGHTYELLOW_EX + "\n📖 YOUR CONTACT LIST 📖")
    if not contacts:
        print(Fore.RED + "No contacts found. Try adding some!")
        return

    print(Fore.LIGHTBLACK_EX + "-" * 55)
    for i, c in enumerate(contacts, 1):
        print(Fore.CYAN + f"{i}. {c['name']}")
        print(Fore.WHITE + f"   📞 {c['phone']} | ✉️  {c['email']} | 🏠 {c['address']}")
        print(Fore.LIGHTBLACK_EX + "-" * 55)

def search_contact(contacts):
    query = input(Fore.LIGHTMAGENTA_EX + "\n🔍 Enter name or phone to search: ").strip().lower()
    results = [c for c in contacts if query in c['name'].lower() or query in c['phone']]

    if results:
        print(Fore.LIGHTGREEN_EX + f"\n✅ Found {len(results)} contact(s):\n")
        for c in results:
            print(Fore.CYAN + f"{c['name']}  ➤  {c['phone']} | {c['email']} | {c['address']}")
    else:
        print(Fore.RED + "\n❌ No matching contact found.")

def update_contact(contacts):
    name = input(Fore.LIGHTCYAN_EX + "\n✏️  Enter name of the contact to update: ").strip().lower()
    for c in contacts:
        if c['name'].lower() == name:
            print(Fore.YELLOW + "Leave a field blank to keep the current value.\n")
            new_phone = input(f"📞 New phone ({c['phone']}): ") or c['phone']
            new_email = input(f"✉️  New email ({c['email']}): ") or c['email']
            new_address = input(f"🏠 New address ({c['address']}): ") or c['address']

            c['phone'], c['email'], c['address'] = new_phone, new_email, new_address
            save_contacts(contacts)
            print(Fore.GREEN + "\n✅ Contact updated successfully!")
            return
    print(Fore.RED + "\n❌ Contact not found.")

def delete_contact(contacts):
    name = input(Fore.LIGHTRED_EX + "\n🗑️  Enter name to delete: ").strip().lower()
    for c in contacts:
        if c['name'].lower() == name:
            confirm = input(Fore.RED + f"Are you sure you want to delete {c['name']}? (y/n): ").lower()
            if confirm == "y":
                contacts.remove(c)
                save_contacts(contacts)
                print(Fore.GREEN + "\n🧹 Contact deleted successfully.")
            else:
                print(Fore.YELLOW + "\n❎ Deletion cancelled.")
            return
    print(Fore.RED + "\n❌ Contact not found.")

# ------------------------- Main Menu -------------------------
def main():
    contacts = load_contacts()

    print(Fore.LIGHTGREEN_EX + "\n🌟 WELCOME TO YOUR PERSONAL CONTACT BOOK 🌟")
    print(Fore.LIGHTGREEN_EX + "🌟 POWERED BY KETKI SANGLIKAR🌟")
    print(Fore.LIGHTBLACK_EX + "Keep your connections safe and organized!\n")

    while True:
        print(Fore.LIGHTMAGENTA_EX + Style.BRIGHT + "\n========== MAIN MENU ==========")
        print(Fore.CYAN + "1️⃣  Add a New Contact")
        print("2️⃣  View All Contacts")
        print("3️⃣  Search Contact")
        print("4️⃣  Update Contact")
        print("5️⃣  Delete Contact")
        print(Fore.RED + "6️⃣  Exit")
        print(Fore.LIGHTMAGENTA_EX + "===============================")

        choice = input(Fore.WHITE + "\n👉 Enter your choice: ").strip()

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
            print(Fore.LIGHTGREEN_EX + "\n👋 Thank you for using Contact Book!")
            print(Fore.LIGHTBLACK_EX + "Closing application...")
            break
        else:
            print(Fore.RED + "\n⚠️  Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
