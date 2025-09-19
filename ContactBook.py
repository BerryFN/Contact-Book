#Contact Book

import json #Creates the file where data is stored
import os #Used to make the clear screen command in terminal

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear') #os.system is for mac systems/linux ('cls')


#Saved Account Logins
def load_accounts():
    if not os.path.exists("Accounts.json"):
        return{}
    with open("Accounts.json", "r") as f:
        return json.load(f)
    
def save_accounts(accounts):
    with open("Accounts.json", "w") as f:
        json.dump(accounts, f)

#Saved Contacts
def load_contact():
    if not os.path.exists("Contacts.json"):
        return{}
    with open("Contacts.json", "r") as f:
        return json.load(f)
    
def save_contacts(contacts):
    with open("Contacts.json", "w") as f:
        json.dump(contacts, f, indent=4)


#First Page
clear_screen()
print("Contact Book")
Enter = input("Press Enter To Start...")
clear_screen()


#Login/Create Account
clear_screen()
print("1.Create Account")
print("2.Login")
print("3.Exit")
Accounts = input("")

if Accounts == '3':
    clear_screen()
    print("Exiting...")
    exit()


#Create Account
if Accounts == '1':

    clear_screen()
    print("Create New Account: ")
    Accounts = load_accounts()
    name = input("Create A Username: ")
    while name in Accounts:
        print("Username already exists!")
        input("Press Enter to try again...")
        clear_screen()
        name = input("Create A Username: ")
    password = input("Create A Password: ")
    Accounts[name] = password
    save_accounts(Accounts)

    while True:
        #Main Program
        clear_screen()
        print("Welcome to your Contact Book, ", name) #name is username that the user creates
        print("1.Save New Contact")
        print("2.View Contacts")
        print("3.Delete a Contact")
        print("4.Exit & Sign Out")
        choice = input("")

        if choice == '4':
            clear_screen()
            print("Signing Out....")
            clear_screen()
            break
        
        if choice == '1':
            clear_screen()
            print("Save A Contact:")
            contact = load_contact()

            if name not in contact:
                contact[name] = []

            contact_name = input("Enter Contact Name Here: ")
            number = input("Enter Contact Number Here: ")
            email = input("Enter Contact Email Here: ")

            contact[name].append({
                "Contact Name": contact_name,
                "Phone Number": number,
                "Email": email
            })

            save_contacts(contact)
            clear_screen()
            print("Contact Saved Succesfully!")
            input("Press Enter To Continue...")
            clear_screen()
            continue

        if choice == '2':
            clear_screen()
            contact = load_contact()

            user_data = contact.get(name, [])
            if user_data:
                print("Here are your saved contacts:")
                sorted_data = sorted(user_data, key=lambda x: x['Contact Name'].lower())
                clear_screen()
                for idx, entry in enumerate(sorted_data, 1):
                    print(f"{idx}. {entry['Contact Name']} - {entry['Phone Number']} - {entry['Email']}")
                input("Press Enter to Continue...")
                clear_screen()
                continue
            else:
                clear_screen()
                print("Contacts")
                print("No Contacts Available!")
                input("Press Enter to Continue...")
                clear_screen()
                continue

        if choice == '3':
            clear_screen()
            contact = load_contact()
            user_data = contact.get(name, [])
            if not user_data:
                print("You have no contacts to delete.")
                input("Press Enter to continue...")
                clear_screen()
                continue
            
            print("Your Contacts:")
            for idx, entry in enumerate(user_data, 1):
                print(f"{idx}. {entry['Contact Name']} - {entry['Phone Number']} - {entry['Email']}")

            try:
                selection = int(input("Enter the number of the contact to delete: "))
                if 1 <= selection <= len(user_data):
                    removed = user_data.pop(selection - 1)
                    contact[name] = user_data  # Update contact list
                    save_contacts(contact)
                    clear_screen()
                    print(f"Deleted contact: {removed['Contact Name']}")
                else:
                    print("Invalid selection.")
            except ValueError:
                print("Invalid input. Please enter a number.")

            input("Press Enter to continue...")
            clear_screen()
            continue
                
            
#Login to Account
elif Accounts == '2':
    Accounts = load_accounts()
    clear_screen()
    name = input("Enter a Username: ")
    password = input("Enter a Password: ")
    while True:
        if name in Accounts and Accounts[name] == password:
            break
        clear_screen()
        print("Invalid login.")
        input("Press Enter to try again...")
        clear_screen()
        name = input("Enter a Username: ")
        password = input("Enter a Password: ")

    clear_screen()
    while True:
        #Main Program
        clear_screen()
        print("Welcome to your Contact Book, ", name) #name is username that the user creates
        print("1.Save New Contact")
        print("2.View Contacts")
        print("3.Delete a Contact")
        print("4.Exit & Sign Out")
        choice = input("")

        if choice == '4':
            clear_screen()
            print("Signing Out....")
            clear_screen()
            break
        
        if choice == '1':
            clear_screen()
            print("Save A Contact:")
            contact = load_contact()

            if name not in contact:
                contact[name] = []

            contact_name = input("Enter Contact Name Here: ")
            number = input("Enter Contact Number Here: ")
            email = input("Enter Contact Email Here: ")

            contact[name].append({
                "Contact Name": contact_name,
                "Phone Number": number,
                "Email": email
            })

            save_contacts(contact)
            clear_screen()
            print("Contact Saved Succesfully!")
            input("Press Enter To Continue...")
            clear_screen()
            continue

        if choice == '2':
            clear_screen()
            contact = load_contact()

            user_data = contact.get(name, [])
            if user_data:
                print("Here are your saved contacts:")
                sorted_data = sorted(user_data, key=lambda x: x['Contact Name'].lower())
                clear_screen()
                for idx, entry in enumerate(sorted_data, 1):
                    print(f"{idx}. {entry['Contact Name']} - {entry['Phone Number']} - {entry['Email']}")
                input("Press Enter to Continue...")
                clear_screen()
                continue
            else:
                clear_screen()
                print("Contacts")
                print("No Contacts Available!")
                input("Press Enter to Continue...")
                clear_screen()
                continue
        
            clear_screen()
        contact = load_contact()
        user_data = contact.get(name, [])

        if choice == '3':
            clear_screen()
            contact = load_contact()
            user_data = contact.get(name, [])
            if not user_data:
                print("You have no contacts to delete.")
                input("Press Enter to continue...")
                clear_screen()
                continue
            
            print("Your Contacts:")
            for idx, entry in enumerate(user_data, 1):
                print(f"{idx}. {entry['Contact Name']} - {entry['Phone Number']} - {entry['Email']}")

            try:
                selection = int(input("Enter the number of the contact to delete: "))
                if 1 <= selection <= len(user_data):
                    removed = user_data.pop(selection - 1)
                    contact[name] = user_data  # Update contact list
                    save_contacts(contact)
                    clear_screen()
                    print(f"Deleted contact: {removed['Contact Name']}")
                else:
                    print("Invalid selection.")
            except ValueError:
                print("Invalid input. Please enter a number.")

            input("Press Enter to continue...")
            clear_screen()
            continue
                