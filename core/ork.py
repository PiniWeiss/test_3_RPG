from core.player import Competitor
from random import randint


class Ork(Competitor):
    weapons = ["axe","sword","knife"]
    def __init__(self, name, type="ork"):
        super().__init__(name)
        self.type = type
        self.speed = randint(0,5)
        self.power = randint(10,15)
        self.armor_rating = randint(2,8)
        self.weapon = Ork.weapons[randint(0,2)]        

    def speek(self):
        print(f"The Ork {self.name} is angry!")
    
    def attack(self, competitor):
        if self.weapon == "knife":
            damage = self.power + randint(1,6) * 0.5
        if self.weapon == "sword":
            damage = self.power + randint(1,6) 
        if self.weapon == "axe":
            damage = self.power + randint(1,6) * 1.5
    
        competitor.hp -= damage