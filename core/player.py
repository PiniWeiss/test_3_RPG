from random import randint

class Competitor:
    def __init__(self, name):
        self.name = name
        self.hp = 50 
        self.roll = 0
    
    def speek(self):
        pass

    def attack(self, competitor):
        pass
        



class Player(Competitor):
    professions = ["healer", "warrior"]
    def __init__(self, name):
        super().__init__(name)
        self.speed = randint(5,10)
        self.power = randint(5,10)
        self.armor_rating = randint(5,15)
        self.profession = Player.professions[randint(0,1)]

    def speek(self):
        return f"The player {self.name} speeking."

    def attack(self, competitor):
        competitor.hp -= self.power + randint(1,6)
        # if competitor.hp <= 0:
        #     print(f"{self.name} won!")
        #     return True
        

