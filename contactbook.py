print("Contact Book App")

#creating dictionary
my_contacts = {}

#menu
print("\n*** MAIN MENU ***")
print("1. Add Contact")
print("2. Delete Contact")
print("3. Search Contact")
print("4. Update Contact")
print("5. View all Contacts")
print("6. Exit")

choice = input("Choose an option (1/2/3/4/5/6):")

if choice =="1":
    name = input("Enter contact number: ")
    phone = input("Enter phone number:")
    my_contacts[name] = phone
    print("\nContact Added Successfully ")

elif choice == "2":
    name = input("Enter contact that you want to delete: ")
    if name in my_contacts.key():
        del(my_contacts[name])
        print("\nContact Deleted Successfully")
    else:
        print("\n Contact not Found!")

elif choice =="3":
    name = input("Enter contact name that you want to search: ")
    if name in my_contacts.keys():
        print("\nContact Found \n Phone Number:", my_contacts[name])
    else:
        print("Contact Not Found")

elif choice == "4":
    name = input("Enter contact name that you want to update: ")
    if name in my_contacts.keys():
        new_phone = input("Enter the new phone number: ")
        my_contacts[name] = new_phone
        print("\nContact Updated Successfully!")
    else:
        print("Contact Updated Successfully")

elif choice =="5":
    if not my_contacts:
        print("\n No Contacts to Display!")
    else:
        print("\n---Displaying All Contacts---")
        for name,phone in my_contacts.items():
            print("Contact Name: ", name, "\nPhone Number: ", phone)

elif choice =="6":
    print("\nExiting the Application... GOOD BYE!!!")
    breakpoint

else:
    print("Invalid Choice! Please choose from options (1/2/3/4/5/6)!")

    