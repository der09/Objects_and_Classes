# Diane Hsieh 
# AM 
# Objects and Classes

from Character import Character

nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]


# displays game menu 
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
    while choice not in ["1" "2", "3", "4", "5", "6", "7"]:
        print("Invalid")
        print()
        choice = input("Enter an option: ")
    return choice 

def update_name(): 
    print()
    new = input("Enter new name: ")
    return new 

def update_role():
    print()
    new = input("Enter new role: ")
    return new 

def update_atk_power():
    print()
    new = input("Enter new attack power: ")
    while new.isdigit() == False: 
        print("Enter whole number")
        print()
        new = input("Enter new attack power: ")

    new = int(new)
    return new 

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


    def choose_character():
        