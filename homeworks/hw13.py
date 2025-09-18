class Hero:
    '''
    Purpose: 
    Represents a hero character that can make attacks to enemies.

    Instance Variables:
        name (str): The name of the hero.
        level (int): The level of the hero.
        strength (int): The strength attribute of the hero.
        magic (int): The magic attribute of the hero.
        HP (int): The health points of the hero, calculated as level * 5.
        hidden (bool): A flag indicating if the hero is currently hidden.

    Methods:
        __init__(self, name, level, strength, magic): Initializes a new instance of the Hero class.
        __repr__(self): Returns a string representation of the hero, including name and current HP.
        attack(self, target): Performs an attack on the specified target, reducing their HP based on the hero's strength.
    '''

    def __init__(self, name, level, strength, magic):
        self.name = name
        self.level = level
        self.strength = strength
        self.magic = magic
        self.HP = self.level * 5
        self.hidden = False

    def __repr__(self):
        return f'{self.name}: {self.HP} HP'

    def attack(self, target):
        if target.hidden:
            print(f'{self.name} can\'t see {target.name}')
        else:
            damege = self.strength + 3
            target.HP -= damege
            print(f'{self.name} attacks {target.name} for {damege} damage')
if __name__ == '__main__':
    thog = Hero("Thog", 5, 3, 2)
    print(thog.level, thog.strength, thog.magic) #5 3 2
    print(repr(thog)) #Thog: 25 HP
    goku = Hero("Goku", 9001, 20, 7)
    print(goku) #Goku: 45005 HP
    goku.hidden = True
    thog.attack(goku) #Thog can't see Goku
    goku.attack(thog) #Goku attacks Thog for 23 damage
    print(thog) #Thog: 2 HP
    goku.attack(thog) #Goku attacks Thog for 23 damage
    print(thog) #Thog: -21 HP


class Thief(Hero):
    """
    Purpose: 
    Represents a thief character with enhanced attributes for stealthy attacks.

    Instance Variables:
        - Inherits instance variables from the Hero class:
            name (str): The name of the thief.
            level (int): The level of the thief.
            strength (int): The strength attribute of the thief.
            magic (int): The magic attribute of the thief.
            HP (int): The health points of the thief, calculated as level * 8.
            hidden (bool): A flag indicating if the thief is currently hidden.
    Methods:
        __init__(self, name, level, magic, strength): Initializes a new instance of the Thief class, inheriting from Hero.
        attack(self, target): Performs a sneak attack on the specified target, reducing their health points based on the thief's strength and level
    
    """
    def __init__(self, name, level, magic, strength):
        Hero.__init__(self , name, level, magic, strength)
        self.HP = self.level * 8
        self.hidden = True

    def attack(self, target):
        if self.hidden:
            damege = (self.strength + self.level) * 4
            self.hidden = False
            target.hidden = False
            target.HP -= damege
            print(f'{self.name} sneak attacks {target.name} for {damege} damage')
        else:
            Hero.attack(self, target)

if __name__ == '__main__':
    print('\n')
    elizabeth = Thief("Elizabeth", 7, 5, 1)
    jack = Thief("Jack", 8, 4, 2)
    print(jack) #Jack: 64 HP
    print(elizabeth) #Elizabeth: 56 HP
    print(elizabeth.hidden, jack.hidden) #True True
    elizabeth.attack(jack) #Elizabeth sneak attacks Jack for 48 damage
    print(elizabeth.hidden, jack.hidden) #False False
    print(jack) #Jack: 16 HP
    jack.attack(elizabeth) #Jack attacks Elizabeth for 7 damage
    print(elizabeth) #Elizabeth: 49 HP




class Mage(Hero):
    def __init__(self, name, level, strength, magic):
        Hero.__init__(self, name, level, strength, magic)
        self.fireballs = magic

    def attack(self, target):
        if self.fireballs == 0:
            Hero.attack(self, target)
        else:
            damege = self.level * 4
            self.fireballs -= 1
            target.hidden = False
            target.HP -= damege
            print(f'{self.name} casts Fireball on {target.name} for {damege} damage')





class Wizard(Mage):
    def __init__(self, name, level, strength, magic):
        Mage.__init__(self, name, level, strength, magic)
        self.HP = self.level * 3
        self.fireballs = magic * 2
   
class Ninja(Thief):
    def __init__(self, name, level, strength, magic):
        Thief.__init__(self, name, level, strength, magic)

    def attack(self, target):
        Thief.attack(self, target)
        self.hidden = True
        self.HP += self.level

if __name__ == '__main__':
    print('\n')
    smeagol = Thief("Gollum", 11, 4, 1)
    bruce = Ninja("Batman", 10, 5, 1)
    print(smeagol) #Gollum: 88 HP
    print(bruce) #Batman: 80 HP
    smeagol.attack(bruce) #Gollum sneak attacks Batman for 60 damage
    print(smeagol.hidden, bruce.hidden) #False False
    print(bruce) #Batman: 20 HP
    bruce.attack(smeagol) #Batman attacks Gollum for 8 damage
    print(smeagol.hidden, bruce.hidden) #False True
    print(bruce) #Batman: 30 HP
    smeagol.attack(bruce) #Gollum can't see Batman
    bruce.attack(smeagol) #Batman sneak attacks Gollum for 60 damage
    print(smeagol) #Gollum: 20 HP
    print(bruce) #Batman: 40 HP
    print(smeagol.hidden, bruce.hidden) #False True