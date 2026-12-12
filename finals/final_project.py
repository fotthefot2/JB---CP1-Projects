# final project, period 1, Judah beagley
import turtle as final_scene
import random

# ===============================================
# ITEM LIBRARY & INVENTORY SYSTEM
# ===============================================
item_catalog = {
    "paint": {"name": "paint bucket and brush", "consumable": False, "damage": 50},
    "basement_key": {"name": "basement key", "consumable": False, "damage": 0},
    "rotten_pickle": {"name": "rotten pickle", "consumable": True, "damage": 999},
    "attic_key": {"name": "attic key (for basement)", "consumable": False, "damage": 0},
}
picked_up_items = []
inventory = []

# ===============================================
# GAME STATE FLAGS
# ===============================================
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
        print("you picked up the " + item_catalog[item_id]["name"] + ".")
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
        print("you used the " + item_catalog[item_id]["name"] + ".")
        if item_catalog[item_id]["consumable"] == True:
            inventory.remove(item_id)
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
            print("- " + item_catalog[item_id]["name"])


# ===============================================
# FIGHT FUNCTIONS
# ===============================================
def roll():
    dice = random.randrange(1, 21)
    if dice > 8:
        return True
    else:
        return False


def fight_spider():
    print("a giant spider drops onto the dashboard!")
    spider_hp = 50
    player_hp = 101
    while spider_hp > 0 and player_hp > 0:
        action = input(
            f"spider hp: {spider_hp} | your hp: {player_hp}\n1. attack\n2. use rotten pickle (if you have it)\n3. attack with paint bucket and brush (if you have it)\nwhat do you do? "
        )
        if action == "1":
            if roll():
                spider_hp = spider_hp - 25
                print("you hit the spider for 25 damage!")
            else:
                print("the spider dodged your attack!")
        elif action == "2":
            if use_item("rotten_pickle"):
                spider_hp = spider_hp - item_catalog["rotten_pickle"]["damage"]
                print("the rotten pickle melts the spider!")
        elif action == "3":
            if use_item("paint"):
                spider_hp = spider_hp - item_catalog["paint"]["damage"]
                print("you used that bucket well. 50 damage!")
        else:
            print("not a valid move")

        if spider_hp > 0:
            if roll():
                player_hp = player_hp - 15
                print("the spider bites you for 15 damage!")

    if player_hp <= 0:
        print("you lost to the spider! game over.")
        start_game()
    else:
        print("you defeated the spider!")
        global spider_defeated
        spider_defeated = True


def fight_trash():
    print("the pile of trash under you starts to consume you.")
    trash_hp = 100
    player_hp = 121
    while trash_hp > 0 and player_hp > 0:
        action = input(
            f"trash hp: {trash_hp} | your hp: {player_hp}\n1. attack\n2. use rotten pickle (if you have it)\n3. attack with paint bucket and brush (if you have it)\nwhat do you do? "
        )
        if action == "1":
            if roll():
                trash_hp = trash_hp - 30
                print("you hit the trash for 30 damage!")
            else:
                print("the trash ate your attack!")
        elif action == "2":
            if use_item("rotten_pickle"):
                trash_hp = trash_hp - item_catalog["rotten_pickle"]["damage"]
                print("the rotten pickle melts the trash!")
        elif action == "3":
            if use_item("paint"):
                trash_hp = trash_hp - item_catalog["paint"]["damage"]
                print("you used that bucket well. 50 damage!")
        else:
            print("not a valid move")

        if trash_hp > 0:
            if roll():
                player_hp = player_hp - 30
                print("the trash consumes you. 30 damage")

    if player_hp <= 0:
        print("you lost to the trash! game over.")
        start_game()
    else:
        print("you defeated the trash")
        global trash_defeated
        trash_defeated = True


def fight_boss():
    print("the man you are looking for pops out ready to fight!")
    boss_hp = 200
    player_hp = 161
    while boss_hp > 0 and player_hp > 0:
        action = input(
            f"boss hp: {boss_hp} | your hp: {player_hp}\n1. attack\n2. use rotten pickle (reduced damage)\n3. use paint bucket and brush (if you have it)\nWhat do you do? "
        )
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
                boss_hp = boss_hp - item_catalog["paint"]["damage"]
                print("the kidnapper gets paint in his mouth! 50 damage!")
        else:
            print("not a valid move")
        if boss_hp > 0:
            if roll():
                player_hp = player_hp - 40
                print("he hits you for 40 damage!")
    if player_hp <= 0:
        print("you lost to the kidnapper. You failed your mission. GAME OVER")
        start_game()
    else:
        print("you saved the day! YOU WON AND SAVED THE CHILD")
        start_game()


# ===============================================
# ROOMS
# ===============================================
def start():
    print("the trail is ahead of you. The rest is pine trees. Only one way.")
    while True:
        choice = input("your options are: \n 1. outside \n 2. inventory \n what do you choose? ")
        if choice == "1":
            outside()
            break
        elif choice == "2":
            show_inventory()
        else:
            print("not a valid room")


def outside():
    print(
        "You're here. There still isn't much to see other than the house and garage. The garage is open and the house door is cracked."
    )
    while True:
        choice = input(
            "your options are: \n 1. house \n 2. garage \n 3. start \n4. inventory \n what do you choose? "
        )
        if choice == "1":
            house()
            break
        elif choice == "2":
            garage()
            break
        elif choice == "3":
            start()
        elif choice == "4":
            show_inventory()
        else:
            print("not a valid room")


def house():
    print(
        "You step inside the dark, dusty house. The air is thick with the smell of mold and decay. You can barely see anything, but you notice a staircase leading up to the attic and a door that seems to lead to the basement."
    )
    while True:
        choice = input(
            "your options are: \n 1. upstairs \n 2. basement \n 3. outside \n 4. inventory \n what do you choose? "
        )
        if choice == "1":
            upstairs()
            break
        elif choice == "2":
            if basement_locked() and basement_second_locked():
                basement()
                break
        elif choice == "3":
            outside()
            break
        elif choice == "4":
            show_inventory()
        else:
            print("not a valid room")


def garage():
    print("you walk into the cluttered garage. Theres an old car parked inside.")
    if not has_item("paint"):
        if input("you see a paint bucket and brush on the shelf. do you want to pick it up? (y/n) ") == "y":
            pick_up("paint")
    else:
        print("you already picked up the paint bucket and brush.")

    while True:
        choice = input("your options are: \n 1. car \n 2. outside \n 3. inventory \n what do you choose? ")
        if choice == "1":
            car()
            break
        elif choice == "2":
            outside()
            break
        elif choice == "3":
            show_inventory()
        else:
            print("not a valid room")


def car():
    print("you walk over to the car. Opening the door, you see some keys on the dashboard.")
    if not has_item("basement_key"):
        if input("do you want to pick up the keys? (y/n) ") == "y":
            if pick_up("basement_key"):
                fight_spider()
    else:
        print("you already picked up the keys and handled the spider.")

    while True:
        choice = input("your options are: \n 1. garage \n 2. inventory \n what do you choose? ")
        if choice == "1":
            garage()
            break
        elif choice == "2":
            show_inventory()
        else:
            print("not a valid room")


def basement_locked():
    global basement_door_1_unlocked
    if basement_door_1_unlocked == True:
        return True
    print("you reach the door and its locked. you check to see if you have the key.")
    if has_item("basement_key"):
        if input("you have the key! do you want to unlock the door? (y/n) ") == "y":
            basement_door_1_unlocked = True
            print("you unlocked the door to the basement.")
            return True
    else:
        print("you don't have the key. you need to find it.")
    return False


def basement_second_locked():
    global basement_door_2_unlocked
    if basement_door_2_unlocked == True:
        return True
    print("you reach the second door and its locked. you check to see if you have the key.")
    if has_item("attic_key"):
        if input("you have the key! do you want to unlock the door? (y/n) ") == "y":
            basement_door_2_unlocked = True
            print("you unlocked the second door to the basement.")
            return True
    else:
        print("you don't have the key. you need to find it.")
    return False


def basement():
    print(
        "you enter the basement. its horribly dark and you can barely see anything. you hear a noise coming from the corner of the room."
    )
    if input("do you want to investigate the noise? (y/n) ") == "y":
        fight_boss()
    else:
        print(
            "you turn back when suddenly you hear the door lock behind you. You look back to see a man with a knife. He lunges at you and you have no choice but to fight!"
        )
        fight_boss()


def upstairs():
    print("you are at the top of the stairs in the upstairs hallway.")
    while True:
        choice = input(
            "your options are: \n 1. room 1 \n 2. kitchen \n 3. attic \n 4. house \n 5. inventory \n what do you choose? "
        )
        if choice == "1":
            room_1()
            break
        elif choice == "2":
            kitchen()
            break
        elif choice == "3":
            attic()
            break
        elif choice == "4":
            house()
            break
        elif choice == "5":
            show_inventory()
        else:
            print("not a valid room")


def kitchen():
    print("you enter the kitchen. something smells awful.")
    if not has_item("rotten_pickle"):
        if input("you see a rotten pickle(heavy damage once) on the counter. do you want to pick it up? (y/n) ") == "y":
            pick_up("rotten_pickle")
    else:
        print("you already picked up the rotten pickle.")

    while True:
        choice = input("your options are: \n 1. upstairs \n 2. inventory \n what do you choose? ")
        if choice == "1":
            upstairs()
            break
        elif choice == "2":
            show_inventory()
        else:
            print("not a valid room")


def room_1():
    print("you enter the bedroom. Its dark and dusty. There is trash everywhere, but in small piles.")
    while True:
        choice = input("your options are: \n 1. bathroom \n 2. upstairs \n 3. inventory \n what do you choose? ")
        if choice == "1":
            bathroom()
            break
        elif choice == "2":
            upstairs()
            break
        elif choice == "3":
            show_inventory()
        else:
            print("not a valid room")


def bathroom():
    print(
        "you enter the bathroom. It seems to be a dual bathroom with another door on the other side. compared to the other room, the trash amount is much more bearable."
    )
    while True:
        choice = input("your options are: \n 1. room 2 \n 2. room 1 \n 3. inventory \n what do you choose? ")
        if choice == "1":
            room_2()
            break
        elif choice == "2":
            room_1()
            break
        elif choice == "3":
            show_inventory()
        else:
            print("not a valid room")


def room_2():
    print(
        "you enter the second bedroom. Dust is everywhere and the trash is at least 3 feet tall everywhere. suddenly, the ground under you begins to collapse."
    )
    if trash_defeated == False:
        fight_trash()
    else:
        print("luckily for you, its a false call and you step out of the collapsing floor.")

    while True:
        choice = input("your options are: \n 1. bathroom \n 2. inventory \n what do you choose? ")
        if choice == "1":
            bathroom()
            break
        elif choice == "2":
            show_inventory()
        else:
            print("not a valid room")


def attic():
    print("you enter the attic.")
    if not has_item("attic_key"):
        if input("you see a key on the floor. do you want to pick it up? (y/n) ") == "y":
            pick_up("attic_key")
    else:
        print("you already picked up the attic key.")

    while True:
        choice = input("your options are: \n 1. upstairs \n 2. inventory \n what do you choose? ")
        if choice == "1":
            upstairs()
            break
        elif choice == "2":
            show_inventory()
        else:
            print("not a valid room")


# ==========================================
# START THE GAME
# ==========================================
def start_game():
    # reset everything if starting or restarting after game over.
    global picked_up_items, inventory, spider_defeated, trash_defeated, boss_defeated, basement_door_1_unlocked, basement_door_2_unlocked
    picked_up_items = []
    inventory = []
    spider_defeated = False
    trash_defeated = False
    boss_defeated = False
    basement_door_1_unlocked = False
    basement_door_2_unlocked = False
    print(
        "Welcome to the game! You are a detective trying to save a kidnapped child. Your mission is to navigate through the house, collect items, and defeat enemies to rescue the child."
    )
    start()


start_game()
