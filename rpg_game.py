import random

class RPG:
    def __init__(self,name,health,attackpower):
        self.name=name
        self.health=health
        self.attackpower=attackpower

    def take_damage(self,damage):
        self.health=self.health-damage
        if self.health<0:
            self.health=0

    def attack(self,other):
        damage=random.randint(1,self.attackpower)
        print(f"{self.name} attacks {other.name} for {damage} damage")
        self.take_damage(damage)

player=RPG("Hadia",50,20)
enemy=RPG("aaaa",48,14)

while player.health > 0 and enemy.health > 0:
    
    enemy.attack(player)
    print(f"{player.name} HP: {player.health}")
    if player.health <= 0:
        print("ALHAMDULILAH! You lost.")
        break

    player.attack(enemy)
    print(f"{enemy.name} HP: {enemy.health}")
    if enemy.health <= 0:
        print("ALHAMDULILAH! enemy defeat yayyy")
        break