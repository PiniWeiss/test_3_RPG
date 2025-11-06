from core.player import Competitor
from random import randint

class Goblin(Competitor):
    weapons = ["axe","sword","knife"]
    def __init__(self, name, type="goblin"):
        super().__init__(name)
        self.type = type
        self.hp = 20
        self.speed = randint(5,10)
        self.power = randint(5,10)
        self.armor_rating = 1
        self.weapon = Goblin.weapons[randint(0,2)]  

    def speek(self):
        print(f"The Goblin {self.name} is angry!")

    def attack(self, competitor):
        if self.weapon == "knife":
            damage = self.power + randint(1,6) * 0.5
        if self.weapon == "sword":
            damage = self.power + randint(1,6) 
        if self.weapon == "axe":
            damage = self.power + randint(1,6) * 1.5
    
        competitor.hp -= damage
    
    def run_away(self):
        pass