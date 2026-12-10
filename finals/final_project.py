#final project, period 1, Judah beagley
import turtle as final_scene

#===============================================
# ITEM LIBRARY & INVENTORY SYSTEM
#===============================================
item_catalog = {
    "paint": {"name": "paint bucket and brush", "consumable": False, "damage": 25},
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
        if item_catalog[item_id].consumable == True:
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
def fight_spider():
    print("a giant spider drops onto the dashboard!")
    spider_hp = 50
    player_hp = 100
    while spider_hp>0 and player_hp > 0:
        action = input (f"spider hp: {spider_hp} | your hp: {player_hp}\n 1. attack 2. use rotten pickle \n 3. attack with paint bucket and brush")