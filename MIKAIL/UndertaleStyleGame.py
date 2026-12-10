import random

item_inventory = []
weapon = "Dagger"
hp = 30
coins = 10
mercy_level = 0

def enemyAttack(enemy):
    damage = random.randint(1, 4)
    enemy.health -= damage
    print(f"You did {damage} damage to {enemy},")

def enemyAttacks():
    damage = random.randint(1, 4)
    hp -= damage
    print(f"{enemy} did {damage} damage to you.")

def fight(enemy):
    print(f"You begin your fight with {enemy}")
    while hp > 0 or enemy.health > 0:
        action = input("Fight(F), Act(A) or Spare(S)").lower()
        if action == "f":
            enemyAttack(enemy)
            enemyAttacks()
        elif action == "a":
            if not item_inventory:
                print("No items to use!")
        elif action == "s":
            if enemy.health > hp:
                print(f"You aren't in a position to spare {enemy} (Enemy has more health than you).")
                enemyAttack()
            elif mercy_level >= 3:
                print("GAME OVER. Pacifist Ending. You never had any intention of ever taking part in such violence, and you never will again.")
            elif hp > enemy.health:
                print(f"You spare {enemy}. +1 mercy")



class BasicEnemy:
    def __init__(self, type, health):
        self.type = type
        self.health = health

SwordMan = BasicEnemy("human", 20)

first_choice = "You find yourself at a crossroads: do you go into the forest(f) or into the city(c)?   "
city_prompt_1 = "A man approaches you, asking you to fight him, and your reward for winning will be his sword and 15 coins, but if you lose,, he will take all your money and your items."

choice1 = input(first_choice).lower()
if choice1 == "c":
    print(city_prompt_1)

elif choice1 == "f":
    print("Forest chosen.")