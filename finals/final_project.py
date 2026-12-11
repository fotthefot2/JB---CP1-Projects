#final project, period 1, Judah beagley
import turtle as final_scene
import random

#===============================================
# ITEM LIBRARY & INVENTORY SYSTEM
#===============================================
item_catalog = {
    "paint": {"name": "paint bucket and brush", "consumable": False, "damage": 50},
    "basement_key": {"name": "basement key", "consumable": False, "damage":0},
    "rotten_pickle" : {"name": "rotten pickle", "consumable": True, "damage":999},
    "attic_key": {"name": "attic key (for basement)", "consumable": False, "damage": 0}
}
picked_up_items = []
inventory = []

#===============================================
# GAME STATE FLAGS
#===============================================
spider_defeated = False
trash_defeated = False
boss_defeated = False
basement_door_1_unlocked = False
basement_door_2_unlocked = False

def can_pick_up(item_id):
    if item_id in picked_up_items:
        print("you already picked that up")
        return False
    else:
        return True

def pick_up(item_id):
    if can_pick_up(item_id):
        picked_up_items.append(item_id)
        inventory.append(item_id)
        print("you picked up the " + item_catalog[item_id.name + "."])
        return True
    else:
        return False

def has_item(item_id):
    if item_id in inventory:
        return True
    else:
        return False
def use_item(item_id):
    if has_item(item_id):
        print("you used the " + item_catalog[item_id.name + "."])
        if item_catalog[item_id].consumable() == True:
            inventory.pop[item_id]
        return True
    else:
        print("you don't have that item.")
        return False

def show_inventory():
    if len(inventory) == 0:
        print("your inventory is empty.")
    else:
        print("inventory:")
        for item_id in inventory:
            print("- " + item_catalog[item_id].name)

#===============================================
# FIGHT FUNCTIONS
#===============================================
def roll(dice=random.randrange(1,21)):
    if dice > 8:
        return True
    else:
        return False
def fight_spider():
    print("a giant spider drops onto the dashboard!")
    spider_hp = 50
    player_hp = 101
    while spider_hp>0 and player_hp > 0:
        action = input (f"spider hp: {spider_hp} | your hp: {player_hp}\n 1. attack 2. \nuse rotten pickle(if you have it) \n 3. attack with paint bucket and brush(if you have it) \n what do you do?")
        if action == "1":
            if roll():
                spider_hp = spider_hp - 25
                print("you hit the spider for 25 damage!")
            else:
                print("the spider dodged your attack!")
        elif action == "2":
            if use_item("rotten_pickle"):
                spider_hp = spider_hp - item_catalog["rotten_pickle"].damage()
                print("the rotten pickle melts the spider!")
        elif action == "3":
            if use_item("paint"):
                spider_hp = spider_hp - item_catalog["paint"].damage()
                print("you used that bucket well. 50 damage!")
        else:
            print("not a valid move")

        if spider_hp > 0:
            if roll():
                player_hp = player_hp - 25
                print("the spider bites you for 15 damage!")

    if player_hp <=0:
        print("you lost to the spider! game over.")
        start_game()
    else:
        print("you defeated the spider!")
        spider_defeated = True

def fight_trash():
    print("the pile of trash under you starts to consume you.")
    trash_hp = 100
    player_hp = 121
    while trash_hp > 0 and player_hp > 0:
        action = input (f"trash hp: {trash_hp} | your hp: {player_hp}\n 1. attack \n2. use rotten pickle(if you have it) \n 3. attack with paint bucket and brush(if you have it) \n what do you do?")
        if action == "1":
                if roll():
                    trash_hp = trash_hp - 30
                    print("you hit the trash for 30 damage!")
                else:
                    print("the trash ate your attack!")
        elif action == "2":
            if use_item("rotten_pickle"):
                trash_hp = trash_hp - item_catalog["rotten_pickle"].damage()
                print("the rotten pickle melts the trash!")
        elif action == "3":
            if use_item("paint"):
                spider_hp = spider_hp - item_catalog["paint"].damage()
                print("you used that bucket well. 50 damage!")
        else:
            print("not a valid move")
        
        if spider_hp > 0:
            if roll():
                    player_hp = player_hp - 30
                    print("the trash consumes you. 30 damage")
        
    if player_hp <=0:
        print("you lost to the trash! game over.")
        start_game()
    else:
        print("you defeated the trash")
        trash_defeated = True
def fight_boss():
    print("the man you are looking for pops out ready to fight!")
    boss_hp = 200
    player_hp = 161
    while boss_hp > 0 and player_hp > 0:
        action = input (f"boss hp: {boss_hp} | your hp: {player_hp}\n1. attack \n2. use rotten pickle(reduced damage) \n3. use paint bucket and brush(if you have it) \nWhat do you do? ")
        if action == "1":
            if roll():
                boss_hp = boss_hp - 35
                print("you hit the kidnapper for 35 damage!")
            else:
                print("the kidnapper deflected your blow.")
        elif action == "2":
            if use_item("rotten_pickle"):
                boss_hp = boss_hp - 100
                print("the kidnapper deflects the pickle, but it still does 100 damage!")
        elif action == "3":
            if use_item("paint"):
                boss_hp = boss_hp - item_catalog["paint"].damage()
                print("the kidnapper gets paint in his mouth! 50 damage!")
        else:
            print("not a valid move")
        if boss_hp > 0:
            if roll():
                player_hp = player_hp - 40
                print("he hits you for 40 damage!")
    if player_hp <=0:
        print("you lost to the kidnapper. You failed your mission. GAME OVER")
        start_game()
    else:
        print("you saved the day! YOU WON AND SAVED THE CHILD")
        start_game()

#===============================================
# ROOMS
#===============================================
start():
print("the trail is ahead of you. The rest is pine trees. Only one way.")
while True:
    choice = input("your options are: \n 1.")