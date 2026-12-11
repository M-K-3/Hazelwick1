import random
import time

item_inventory = []
weapon = "Dagger"
hp = 30
max_hp = 30
coins = 10
mercy_level = 0
damage_boost = 0


class BasicEnemy:

    def __init__(self, name, enemy_type, health):
        self.name = name
        self.type = enemy_type
        self.health = health

    def __str__(self):
        return self.name


def playerAttack(enemy):
    global damage_boost
    base_damage = random.randint(1, 4) if weapon == "Dagger" else random.randint(3, 7)
    total_damage = base_damage + damage_boost
    damage_boost = 0

    enemy.health -= total_damage
    print(f"You attack with your {weapon} for {total_damage} damage! {enemy.health} HP left.")


def enemyAttack(enemy):
    global hp
    damage = random.randint(1, 4)
    hp -= damage
    print(f"{enemy} did {damage} damage to you. ({hp} HP left)")


def useItem():
    global hp, damage_boost
    if not item_inventory:
        print("No items to use!")
        return False

    print(f"Inventory: {item_inventory}")
    choice = input("Type item name to use (or 'cancel'): ").strip().lower()

    if choice == "healing potion" and "Healing Potion" in item_inventory:
        item_inventory.remove("Healing Potion")
        heal_amount = 10
        hp = min(max_hp, hp + heal_amount)
        print(f"You drank a Healing Potion! Restored {heal_amount} HP. (Current HP: {hp})")
        return True
    elif choice == "damage potion" and "Damage Potion" in item_inventory:
        item_inventory.remove("Damage Potion")
        damage_boost = 5
        print("You drank a Damage Potion! Your next attack deals +5 bonus damage.")
        return True
    else:
        print("Item not used.")
        return False


def fight(enemy):
    global hp, mercy_level
    print(f"You begin your fight with {enemy}!")

    while hp > 0 and enemy.health > 0:
        action = input("Fight(F), Act(A) or Spare(S): ").lower()

        if action == "f":
            playerAttack(enemy)
            time.sleep(1)
            if enemy.health > 0:
                enemyAttack(enemy)

        elif action == "a":
            if useItem():
                time.sleep(1)
                enemyAttack(enemy)

        elif action == "s":
            if enemy.health < 10 and (hp - enemy.health) > 5:
                mercy_level += 1
                if mercy_level >= 3:
                    print("GAME OVER. Pacifist Ending. You never had any intention of taking part in such violence.")
                    exit()
                print(f"You spare {enemy}. +1 mercy (Total: {mercy_level})")
                return "spared"
            else:
                print(f"You aren't in a position to spare {enemy}! (Enemy needs < 10 HP and you need > 5 HP more than them)")
                time.sleep(1)
                enemyAttack(enemy)
        else:
            print("Invalid choice. Pick F, A, or S.")

    if hp <= 0:
        print(f"You were defeated by {enemy}!")
        return "lost"
    elif enemy.health <= 0:
        print(f"You defeated {enemy}!")
        return "won"



SwordMan = BasicEnemy("SwordMan", "human", 20)
troll = BasicEnemy("Troll", "troll", 25)

first_choice = "You find yourself at a crossroads: do you go into the forest(f) or into the city(c)? "
city_prompt_1 = "A man approaches you, asking you to fight him. Reward: his sword and 15 coins. Loss: all your money and items. Yes(y) or No(n)? "
coward = "'I wasn't asking,' he says."
spared = "Your mercy allowed you to leave the man in the dust and take his Sword and Coins. Good job!"
forest_prompt_1 = "In the forest, you collect ingredients for a Healing Potion and a Damage Potion! (+2 items added)"
trollchoice = "You encounter a troll! Run away(R) or Stay to Fight(S)? "
buy = "In the end, you never needed to use the healing potion. Your life from then on had no excitement, no joy, and no happiness. GAME OVER"
buy2 = "In the end, you never needed to use the damage potion. Your life from then on had no excitement, no joy, and no happiness. GAME OVER"

choice1 = input(first_choice).strip().lower()

if choice1 == "c":
    choice2 = input(city_prompt_1).strip().lower()
    if choice2 == "n":
        print(coward)

    outcome = fight(SwordMan)

    if outcome == "won":
        weapon = "Sword"
        coins += 15
        print(f"You gained the Sword and 15 coins! (Coins: {coins})")
        
    elif outcome == "lost":
        coins = 0
        item_inventory.clear()
        print("He takes every last coin and item, leaving you with nothing. GAME OVER.")
        exit()
    elif outcome == "spared":
        coins += 15
        weapon = "Sword"
        print(spared)

    if outcome in ("won", "spared"):
            shopchoice = input("You continue walking through the city and find a shop! Buy something? (Y/N)").strip().lower()
            time.sleep(1.5)
            if shopchoice == "y":
                answer = input("The seller welcomes you in, a range of items are here for you to buy. Would you  like to buy a damage potion for 10 coins(d), healing potion for 13 coins(h) or beg for a job(b)?     ").strip().lower()
                if answer == "d" and coins >= 10:
                    coins -= 10
                    item_inventory.append("Damage Potion")
                    print(f"Damage potion purchased, coins amount: {coins}")
                    time.sleep(3)
                    print(buy2)
                elif answer == "h" and coins >= 13:
                        coins -= 13
                        item_inventory.append("Healing Potion")
                        print(f"Healing potion purchased, coins amount: {coins}")
                        time.sleep(3)
                        print(buy)
                elif answer == "b":
                    print("The shopkeeper says they could use some help, you lay down your arms and commit to a life of hard work. GAME OVER")
            elif shopchoice == "n":
                print("You walk along, but hear your mother calling you back for dinner. You are a bit hungry, so you decide to leave it off for today. GAME OVER")

elif choice1 == "f":
    print(forest_prompt_1)
    item_inventory.append("Healing Potion")
    item_inventory.append("Damage Potion")
    time.sleep(1.5)

    trollchoiceanswer = input(trollchoice).strip().lower()
    time.sleep(1)

    if trollchoiceanswer == "r":
        print("GAME OVER! Death. Your cowardice caused the troll to chase you down.")
        exit()
    elif trollchoiceanswer == "s":
        outcome = fight(troll)
        if outcome == "won":
            print("You survived the troll encounter!")
            print("Shook up by the troll, you run off into the forest.")
            time.sleep(1.5)
            print("You tripped.")
            time.sleep(1.5)
            print("There was a sharp rock and you fell directly on it")
            time.sleep(1.5)
            print("It punctured your heart")
            time.sleep(1.5)
            print("game over...")
        elif outcome == "lost":
            print("GAME OVER. The troll defeated you.")
            exit()
