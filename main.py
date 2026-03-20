# agenda
# Requisitos
# salvar / editar / deletar / marcar como favorito

from os import system

contacts = []


def save_contact(number, name, contacts):
    contacts.append({"number": number, "name": name, "favorite": False})
    print("Contact saved successfully.")


def list_contact(contacts):
    if not contacts:
        print("No contacts found.")
        return
    for i, contact in enumerate(contacts, 1):
        if contact["favorite"]:
            print(f"{i}. {contact['name']} - {contact['number']} (Favorite)")
        else:
            print(f"{i}. {contact['name']} - {contact['number']}")


def edit_contact(number, name, contacts, index):
    contacts[index]["number"] = number
    contacts[index]["name"] = name
    print("Contact updated successfully.")


def delete_contact(index, contacts):
    contacts.pop(index)
    print("Contact deleted successfully.")


def mark_favorite(index, contacts):
    contacts[index]["favorite"] = True
    print("Contact marked as favorite.")


def unmark_favorite(index, contacts):
    contacts[index]["favorite"] = False
    print("Contact marked as favorite.")


print("Welcome to Contact App")

while True:
    print("Options")
    print("1. List contacts")
    print("2. Save Contact")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. Mark Favorite")
    print("6. Unmark Favorite")
    print("7. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        system("cls")
        list_contact(contacts)
    elif choice == "2":
        system("cls")
        number = input("Enter the contact number: ")
        name = input("Enter the contact name: ")
        save_contact(number, name, contacts)
    elif choice == "3":
        system("cls")
        list_contact(contacts)
        index = int(input("Enter the contact number to edit: ")) - 1
        number = input("Enter the new contact number: ")
        name = input("Enter the new contact name: ")
        edit_contact(number, name, contacts, index)
    elif choice == "4":
        system("cls")
        list_contact(contacts)
        index = int(input("Enter the contact number to delete: ")) - 1
        delete_contact(index, contacts)
    elif choice == "5":
        system("cls")
        list_contact(contacts)
        index = int(input("Enter the contact number to mark as favorite: ")) - 1
        mark_favorite(index, contacts)
    elif choice == "6":
        system("cls")
        list_contact(contacts)
        index = int(input("Enter the contact number to unmark as favorite: ")) - 1
        unmark_favorite(index, contacts)
    elif choice == "7":
        system("cls")
        break
    else:
        print("Invalid choice. Please try again.")
