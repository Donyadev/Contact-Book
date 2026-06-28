# Contact Boook
import json


# Show menu
def show_menu():
    # Menu
    print("========= CONTACTBOOK Menu =========")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Save Contact")
    print("7. Load Contact")
    print("8. Exit")
    print("================================")


# Menu
def choice_menu(message, num1 , num2 , errormessage):
    while True:
        try:
            number=int(input(message))
            if num1<=number<=num2:
                return number
            else:
                print(errormessage)
        except ValueError:
            print("Please enter a number")


# Add
def exist_input(message, contacts, error_message, field=None):
    while True:
        value = input(message).strip().lower()

        if not value:
            print("Input can't be empty!!!")
            continue

        #  name
        if field is None:
            if value in contacts:
                print(error_message)
            else:
                return value

        # برای email و phone
        else:
            if any(info[field] == value for info in contacts.values()):
                print(error_message)
            else:
                return value


# View
def view_contacts(contacts,errormessage):
        if not contacts:
            print(errormessage)
        else:
            print("====== Your Contact ======")
            for name, info in contacts.items():
                print(f"   Name  : {name}")
                print(f"   Email : {info['email']}")
                print(f"   Phone : {info['phone']}")
                print()


# Search
def search_contact(message,contacts,errormessage):

    name = input(message).strip().lower()
    print("====== Your Contact ======")
    if name in contacts:
        print(f"   Name  : {name}")
        print(f"   Phone : {contacts[name]['phone']}")
        print(f"   Email : {contacts[name]['email']}")
    else:
        print(errormessage)


# Edit
def edit_contact(message,contacts):
    while True:
       edit = input(message).strip().lower()
       if edit !="":
          if edit in contacts:
             print("Current Information")
             print(f"Name  : {edit}")
             print(f"Phone : {contacts[edit]['phone']}")
             print(f"Email : {contacts[edit]['email']}")
             return edit
          else:
             print("Contact does not exist!!!")

       else:
          print("Input cant be empty!!!")


# Delete
def delete_contact(message,contacts,errormessage1,errormessage2):
        if not contacts:
            print(errormessage2)
            return
        for name, info in contacts.items():
            print(f"Name : {name}")
            print(f"Email: {info['email']}")
            print(f"Phone: {info['phone']}")
            print("----------------------")
        delete_name= input(message).strip().lower()
        if delete_name not in contacts:
            print(errormessage1)
        else:
            contacts.pop(delete_name)
            print("Contact deleted successfully!!!")


# Save
def save_contact(contacts):

    if not contacts:
        print("Contact Book is empty!!!")
    else:
        with open("ContactBook.json", "w",encoding="utf-8") as file:
            json.dump(contacts, file,indent=4)
            print("Contact Book saved successfully!!!")


# Load
def load_contacts():
    try:
        with open("ContactBook.json", "r",encoding="utf-8") as file:
            loaded_contacts = json.load(file)

        print("Contacts loaded successfully!")
        return loaded_contacts

    except FileNotFoundError:
        print("No saved contacts found!")
        return {}

    except json.JSONDecodeError:
        print("Contacts file is empty!")
        return {}


# Exit
def str_check(message):

    while True:

        exit_opt = input(message).lower()

        if exit_opt == "y":
            return True

        elif exit_opt == "n":
            return False

        else:
            print("Enter only y/n")


# Main
contacts={}

while True:

    show_menu()

    choice = choice_menu("Enter Menu choice: ", 1, 8,
                      "Error:choose between 1 and 8")
    # Add
    if choice == 1:
        name = exist_input("Enter your name: ",contacts,"Name exists!!!")
        email = exist_input("Enter your email: ",contacts,"Email exists!!!","email")
        phone = exist_input("Enter your phone: ",contacts,"Phone exists!!!","phone")
        contacts[name]= {"phone":phone,"email":email}
        print("Contact added successfully!!!")

    # View
    elif choice == 2:
        view_contacts(contacts,"No contacts found!!!!")

    # Search
    elif choice == 3:
      search_contact("Enter your name to find:",contacts,
                                    "No contact found!!!")

    # Edit
    elif choice == 4:

        if not contacts:
            print("Contact Book is empty!!!")
            continue
        view_contacts(contacts,"No contacts found!!!!")

        old_name= edit_contact("Enter Name to edit:",contacts)
        if old_name is None:
            continue

        print("1.Edit Name")
        print("2.Edit Email")
        print("3.Edit Phone")

        opt = choice_menu("choose your option to edit: ", 1, 3,
                          "Error:choose between 1 and 3")

        if opt == 1:
            new_name=exist_input("Enter new Name:",contacts,"Name already exists!!!")
            contacts[new_name] = contacts[old_name]
            contacts.pop(old_name)
            print("Contact edited successfully!!!")

        elif opt == 2:
            new_email=exist_input("Enter new Email:",contacts,"Email already exists!!!","email")
            contacts[old_name]["email"]=new_email
            print("Contact edited successfully!!!")

        elif opt == 3:
            new_phone=exist_input("Enter new Phone:",contacts,"Phone already exists!!!","phone")
            contacts[old_name]["phone"]=new_phone
            print("Contact edited successfully!!!")

    # Delete
    elif choice == 5:
        delete_contact("Enter your name to delete:",
                               contacts,"Contact not found!!!","Contact Book is empty!!!")

    # Save
    elif choice == 6:
        save_contact(contacts)
    #Load
    elif choice == 7:
       contacts= load_contacts()

    # Exit
    elif choice == 8:

        if  str_check("Are you sure you want to exit? (y/n): "):
            print("Thank you for using Contact Book! :)")
            print("Goodbye!")
            break

