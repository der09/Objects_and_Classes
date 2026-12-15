class Character:
    # initializes the character with a name, role, attack power, health, and potions
    def __init__(self, name, role, attack_power): 
        self.name = name 
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2

    # shows current stats
    def show_info(self):
        print(f"{self.name} | {self.role} | Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potions}")

    # attacks another character and reduces their health by the attack power of the attacker
    def attack(self, target):
        if self.health == 0: 
            print(f"{self.name} is dead and can't attack")
            return 
        if target.health == 0:
            print(f"{target.name} is dead and can't attack")
            return 
        target.health -= self.attack_power

        if target.health < 0: 
            target.health = 0

        print(f"{self.name} attacks {target.name} for {self.attack_power} damage")
        print(f"{target.name} has {target.health}/100 health remaining")
        if target.health == 0: 
            print(f"{target.name} was knocked out")

    # using a potion, restores 25 health to the character, but can't exceed 100 health and can't be used if the character is dead or has no potions left
    def use_potion(self): 
        if self.health == 0: 
            print(f"{self.name} is knocked out and can't use a potion")
        elif self.health == 100: 
            print(f"{self.name} is already at full health")
        elif self.potions == 0: 
            print(f"{self.name} has no more potions left to use")
        else: 
            self.potions -= 1
            self.health = self.health + 25
            if self.health > 100: 
                self.health = 100
            print(f"{self.name} now has {self.health}/100 health and {self.potions} potions.")

    # training and increases the attack power of the character by 5, but can't exceed 50 attack power and can't be used if the character is dead
    def train(self): 
        if self.health == 0: 
            print(f"{self.name} is knocked out and can't train")
            return 
        self.attack_power = self.attack_power + 5
        if self.attack_power > 50: 
            self.attack_power = 50
        print(f"{self.name} now has {self.attack_power} attack power")

    # resting and can restore 30 health to the character, but can't exceed 100 health and also revives a dead character with 30 health
    def rest(self):
        if self.health == 0: 
            self.health = 30 
        else: 
            self.health = min(100, self.health + 30)
        print(f"{self.name} now has {self.health}/100 health")

    # changing name and removes and extra space and makes sure name isn't blank 
    def change_name(self, new_name): 
        new_name = new_name.strip()
        if new_name == "":
            print("Name can't be blank")
        else:
            self.name = new_name

    # changing role and make sure role is either warrior, mage, or archer
    def change_role(self, new_role): 
        new_role = new_role.strip().lower() 
        if new_role in ["warrior", "mage", "archer"]:
            self.role = new_role 
        else: 
            print("Role must be either warrior, mage, or archer")

    # changing attack power if it is a whole number between 1 and 50
    def change_attack_power(self, new_power):
        if isinstance(new_power, int) and 1 <= new_power <= 50: 
            self.attack_power = new_power
        else: 
            print("Attack power must be a whole number between 1 and 50")

