people_and_toys = {
    "Parker": ["Silence from Elijah"]
    
}
user_input = input("""
                   1. Add a person
                   2. Add a toy to a person's list
                   3. Check a person's list
                   4. View all names
                   5. View all toys
                   6. View all names and toys
                   7. Exit
                   Choose an option (1-7): """)

if user_input == "1":
    name = input("What is the name of the person you want to add: ")
    people_and_toys[name] = []
elif user_input == "2":
    name = input("Enter the name of the person: ")

    if name in people_and_toys:
        toy = input("Enter a toy to add to their list: ")
        people_and_toys[name].append(toy)
    else:
        print("That person is not on the list.")
elif user_input == "3":
    name = input("What is the name of the person's list you want to see: ")
    
    if name in people_and_toys:
        print(people_and_toys[name])
    else:
        print("That person is not on the list")
elif user_input == "4":
    for key in people_and_toys:
        print(key)
elif user_input == "5":
    for values in people_and_toys.values():
        print(values)
elif user_input == "6":
    for items in people_and_toys.items():
        print(items)
elif user_input == "7":
    print("Merry Christmas!")
    quit()
    

