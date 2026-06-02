contacts = {}

while True:
    name = input("Enter name (or exit): ")

    if name == "exit":
        break

    phone = input("Enter phone number: ")
    contacts[name] = phone

print(contacts)