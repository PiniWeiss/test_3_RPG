from core.goblin import Goblin
from core.ork import Ork
from core.player import Player
from random import randint

class Game: 
    monster_type = ["ork","goblin"]
    def __init__(self, name="Dungeons and Monsters"):
        self.name = name
        self.competitors = {}
    
    def show_menu(self):
        return int(input("Do you want to start playing? 1 for yes. 0 for exit."))

    def creat_player(self):
        player_game = Player(input("Enter your name: "))
        return player_game
    
    def choose_random_monster(self):
        type_m = Game.monster_type[randint(0,1)]
        if type_m == "ork":
            monster_game = Ork(input("Choose the monster name: "))
            return monster_game
        if type_m == "goblin":
            monster_game = Goblin(input("Choose the monster name: "))
            return monster_game
        
    def add_ompetitors(self):
        self.competitors["player"] = (self.creat_player())
        self.competitors["monster"] = (self.choose_random_monster())

    def battle(self, player:Player, monster:Ork|Goblin):
        for c in self.competitors:
            self.competitors[c].roll = self.roll_dice(6)
        while self.competitors["monster"].hp>0 and self.competitors["player"].hp > 0:
            if self.competitors["player"].roll >= self.competitors["monster"].roll:
                
                self.competitors["player"].roll = self.roll_dice(20)
                if self.competitors["player"].roll + self.competitors["player"].speed > self.competitors["monster"].armor_rating:
                    self.competitors["player"].attack(self.competitors["monster"])
                    print(f"{self.competitors["player"].name} has {self.competitors["player"].hp} hp.")
                    print(f"{self.competitors["monster"].name} has {self.competitors["monster"].hp} hp.")
                else:
                    self.competitors["monster"].attack(self.competitors["player"])
                    print(f"{self.competitors["monster"].name} has {self.competitors["monster"].hp} hp.")
                    print(f"{self.competitors["player"].name} has {self.competitors["player"].hp} hp.")

            if self.competitors["monster"].roll > self.competitors["player"].roll:
                
                self.competitors["monster"].roll = self.roll_dice(20)
                if self.competitors["monster"].roll + self.competitors["monster"].speed > self.competitors["monster"].armor_rating:
                    self.competitors["monster"].attack(self.competitors["player"])
                    print(f"{self.competitors["monster"].name} has {self.competitors["monster"].hp} hp.")
                    print(f"{self.competitors["player"].name} has {self.competitors["player"].hp} hp.")
                else:
                    self.competitors["player"].attack(self.competitors["monster"])
                    print(f"{self.competitors["player"].name} has {self.competitors["player"].hp} hp.")
                    print(f"{self.competitors["monster"].name} has {self.competitors["monster"].hp} hp.")
        for c in self.competitors:
            if self.competitors[c].hp > 0:
                print(f"{self.competitors[c].name} won!")


    def roll_dice(self, sides:int):
        return randint(1,sides)
    
    def check_win(self, curret_p, other_p):
        if other_p.hp <= 0:
            print(f"{curret_p.name} won!")
            return True
        
        
    
    def start(self):
        decision = self.show_menu()
        if decision == 1:
            self.add_ompetitors()
            self.battle(self.competitors["player"], self.competitors["monster"])
        elif decision == 0:
            print("OK maybe another time.")
        