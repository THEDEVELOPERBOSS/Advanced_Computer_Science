people_and_toys = {
    "Frank": {"Age": 11, "Address": "123 Sketch Street", "Wish List": ["C4"]},
    "Bill": {"Age": 15, "Address": "543 Other Street", "Wish List": ["AK-47"] }
    
}
def add_person():
    name = input("What is the name of the person you want to add: ")
    age = int(input("What is their age: "))
    address = input("What is their address: ")
    wish_list = input("What is on their wish list: ")

    people_and_toys[name] = {
        "Age": age,
        "Address": address,
        "Wish List": wish_list
    }
def add_toy():
    name = input("Enter the name of the person: ")

    if name in people_and_toys:
        toy = input("Enter a toy to add to their list: ")
        people_and_toys[name]["Wish List"].append(toy)
    else:
        print("That person is not on the list.")
def check_list():
    name = input("Whose information would you like to see: ")

    if name in people_and_toys:
        print(f"\n--- {name}'s Information ---")
        print(f"Age: {people_and_toys[name]['Age']}")
        print(f"Address: {people_and_toys[name]['Address']}")
        print("Wish List:")

        for toy in people_and_toys[name]["Wish List"]:
            print(f" - {toy}")

    else:
        print("That person is not on the list.")
def view_names():
    for key in people_and_toys:
        print(key)
def view_toys():
    for name, values in people_and_toys.items():
        print(f"\n{name}'s Toys:")
        for toy in values["Wish List"]:
            print(f" - {toy}")
def view_everything():
    for name in people_and_toys:
        print(f"\n--- {name}'s Information ---")
        print(f"Age: {people_and_toys[name]['Age']}")
        print(f"Address: {people_and_toys[name]['Address']}")
        print("Wish List:")
        for toy in people_and_toys[name]["Wish List"]:
            print(f" - {toy}")
        
while True:
    user_input = input("""
                    1. Add a person
                    2. Add a toy to a person's list
                    3. Check a person's information
                    4. View all names
                    5. View all toys
                    6. View all names and toys
                    7. Exit
                    Choose an option (1-7): """)

    if user_input == "1":
        add_person()
    elif user_input == "2":
        add_toy()
    elif user_input == "3":
        check_list()
    elif user_input == "4":
        view_names()
    elif user_input == "5":
        view_toys()
    elif user_input == "6":
        view_everything()
    elif user_input == "7":
        print("Merry Christmas!")
        break
    else:
        print("Invalid selection. Please choose 1-7.")

