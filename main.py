import describe
import db

print("""\n
               DREAM CALCULATOR\n
Enter data and your dreams will be calculated!\n\n""")

while True:
    choice = input("[a]dd entry, [r]ead data, [d]escribe data, [u]ncommit data, [e]rase data, [q]uit\n").lower()
    if choice == "a":
        db.add_data()
    elif choice == "r":
        db.read_data()
    elif choice == "d":
        describe.describe_data()
    elif choice == "u":
        db.uncommit_data()
    elif choice == "e":
        db.erase_data()
    elif choice == "q":
        db.close_con()
        break
    else:
        print("Input not recognized\n")