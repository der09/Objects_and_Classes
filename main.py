# Diane Hsieh 
# AM 
# Objects and Classes

from Character import Character

nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]


# displays game menu, checks the choice if it's valid and then returns the choice if it's valid 
def game_menu(): 
    print()
    print("Adventure Arena")
    print() 
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")
    print()

    choice = input("Enter an option: ")
    while choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Invalid")
        print()
        choice = input("Enter an option: ")
    return choice 


# updates the name 
def update_name(): 
    print()
    new = input("Enter new name: ")
    return new 

# updates the role
def update_role():
    print()
    new = input("Enter new role: ")
    return new 

# updates the attack power
def update_atk_power():
    print()
    new = input("Enter new attack power: ")
    while new.isdigit() == False: 
        print("Enter whole number")
        print()
        new = input("Enter new attack power: ")

    new = int(new)
    return new 


# make sures that target and attacker exist and that they aren't the same character 
def attack_target():
    character_names = []
    for character in characters:
        character_names.append((character.name).lower())

    print(f"Avaliable characters: {character_names}")
    attacker = ((input("Choose an attacker: ")).strip()).lower()
    while attacker not in character_names: 
        print("Attacker does not exist")
        attacker = ((input("Choose an attacker: ")).strip()).lower()

    target = ((input("Choose a target: ")).strip()).lower()
    while target not in character_names or target == attacker:
        if target not in character_names:
            print("Character doesn't exist")
        elif target == attacker: 
            print("Can't choose same target and attacker")
        target = ((input("Choose a target: ")).strip()).lower()

    for character in characters: 
        if (character.name).lower() == attacker:
            attacker = character
        if (character.name).lower() == target:
            target = character 

    attacker.attack(target)


# allows the user to choose a character from the list of characters and returns the character object that was chosen
def choose_character():
    character_names = [] 
    for character in characters: 
        character_names.append((character.name).lower())
    print(f"Avaliable characters: {character_names}")
    character_choice = ((input("Choose a character: ")).strip()).lower()
    while character_choice not in character_names:
        print("Character does not exist")
        character_choice = ((input("Choose a character: ")).strip()).lower()
    for character in characters: 
        if (character.name).lower() == character_choice:
            choice = character
    return choice


# shows the profile editing menu and allows the user to change the name, role, or attack power of a character
def profile_editing(char):
    choice = "0"
    while choice != "4":
        print()
        print()
        print("Profile Editing")
        print()
        print("1. Change name")
        print("2. Change role")
        print("3. Change attack power")
        print("4. Return to main menu")

        choice = input("Choose an option: ").lower()
        if choice not in ["1", "2", "3", "4"]:
            print("Invalid")
            print()
            choice = input("Choose an option: ").lower()

        if choice == "1":
            new_name = update_name()
            char.change_name(new_name)
        elif choice == "2":
            new_role = update_role()
            char.change_role(new_role)
        elif choice == "3":
            new_atk_power = update_atk_power()
            char.change_attack_power(new_atk_power)

choice = game_menu()


# looping the menu and runs the action player chooses until they choose to exit the game
while choice != "7":
    if choice == "1":
        print()
        for character in characters:
            character.show_info()
    elif choice == "2":
        attack_target()
    elif choice == "3":
        char = choose_character()
        char.use_potion()
    elif choice == "4":
        char = choose_character()
        char.train()
    elif choice == "5":
        char = choose_character()
        char.rest()
    elif choice == "6":
        char = choose_character()
        profile_editing(char)
    choice = game_menu()

print()
print()
print("Thanks for playing!")
print()
print()

# questions
"""
1. The class is Character. The variables that are nova, ember, and ash refer to its objects. 
2. In nova.attack(ember), nova is self and ember is target. 
3. Ash's health is the same because Nova's attack changes the target object's health only. 
4. If a character health is 10 and takes 25 damge then the health becomes 0 because health can't go negative.  
5. the menu uses the object's current name so changing nova.name makes it become Blaze. 
"""