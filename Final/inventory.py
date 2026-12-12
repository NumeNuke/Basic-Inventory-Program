import csv
from item import Item
from weapon import Weapon
from armor import Armor
from consumable import Consumable


# This stores the info for the objects and adds to them

class Inventory:
    '''
    Inventory class that has a name param.
    '''
    def __init__(self, name: str) -> None:
        '''
        make an empty Inventory object.
        '''
        self.name = name
        self.items = {}

#   if the item name is in my items dict. it adds to the amount. if not, makes a new instance
    def add_item(self, item: Item) -> None:
        '''
        adds a new item to the inventory or increases the item amount and has a item param.
        '''
        if item.name in self.items:
            self.items[item.name].add_quantity(item.quantity)
        else:
            self.items[item.name] = item

#   Removes item amount , checks if its valid, deletes item from inventory
    def remove_item(self, name: str, amount: int) -> None:
        '''
        removes a item from the inventory and checks if amount can be removed.Has a name and amount param.
        '''
        if name not in self.items:
            raise ValueError("Item not found in Inventory")
        else:
            self.items[name].remove_quantity(amount)
            if self.items[name].quantity == 0:
                self.items.pop(name)

    #Saves file in csv format to nearby file (WAS WRITTEN WITH AI)
    def save(self) -> None:
        '''
        Saves the inventory to the csv file.
        '''
        with open(f'{self.name}.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            for item in self.items.values():
                writer.writerow(item.to_row())

    #starts empty and opens selected CSV, reads the file and slots in each name and stat.
    #(WAS WRITTEN WITH AI)
    def load(self) -> None:
        '''
        loads the inventory from valid csv files if available.
        '''
        self.items = {}
        with open(f'{self.name}.csv', newline='') as file:
            reader = csv.reader(file)
            for row in reader:
                item_type = row[0]
                name = row[1]
                quantity = int(row[2])
                stat = int(row[3])
                if item_type == 'weapon':
                    new_item = Weapon(name, quantity, stat)
                elif item_type == 'armor':
                    new_item = Armor(name, quantity, stat)
                elif item_type == 'consumable':
                    new_item = Consumable(name, quantity, stat)
                self.add_item(new_item)