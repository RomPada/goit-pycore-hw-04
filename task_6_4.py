
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    name, phone = args
    if name in contacts: 
        return f"{name} is already listed."
    else:
        contacts[name] = phone
        return "Contact added."
    
def show_contact(args, contacts):
    name = args[0]
    if name in contacts:
        return f"{name}: {contacts[name]}"
    else:
        return f"Contact {name} not found."
    
def all_contacts(contacts):
    if contacts:
        result = "All contacts:\n"
        for name, phone in contacts.items():
            result += f"  {name}: {phone}\n" 
        return result.strip()
    else:
        return "List is empty."

def change_phone(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact changed."

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    print("Print 'help' for all commands.")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command in ["hello", "hi"]:
            print("How can I help you?")
        elif command == "help":
            print("Commands: add <name> <phone>, change <username> <new phone>, show <name>, all, exit (close)")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "phone":
            print(show_contact(args, contacts))
        elif command == "all":
            print(all_contacts(contacts))
        elif command == "change":
            print(change_phone(args, contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
