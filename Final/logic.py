from PyQt6.QtWidgets import QMainWindow
from inventory_gui import Ui_InventoryManager
from inventory import Inventory
from weapon import Weapon
from armor import Armor
from consumable import Consumable
import os

#uses premade class and fills it with the added widgets
class Logic(QMainWindow,Ui_InventoryManager):
    '''
    Connects all the buttons to the main window interface gui.
    '''
    def __init__(self) -> None:
        '''
        makes a window and a empty inventory class aswell as connects all the buttons to their functions.
        '''
        super().__init__()
        self.setupUi(self)
        self.inventory = Inventory('untitled')
        self.addButton.clicked.connect(self.add_item)
        self.removeButton.clicked.connect(self.remove_item)
        self.saveButton.clicked.connect(self.save_inventory)
        self.refresh_load_list()
        self.loadButton.clicked.connect(self.load_inventory)
        self.newButton.clicked.connect(self.new_inventory)

    #refreshes the display
    def refresh_display(self) -> None:
        '''
        clears and remakes the display window as well as the values.
        '''
        self.inventoryWidget.clear()
        for item in self.inventory.items.values():
            self.inventoryWidget.addItem(f'{item.name} x{item.quantity}')

    # Adds item to the inventory dict.
    def add_item(self) -> None:
        '''
        adds the item and quantity to the inventory window and checks if amount is selected.
        '''
        self.messageLabel.setText("")
        if self.shopWidget.currentItem() is None:
            self.messageLabel.setText("Select an item first to add or remove")
            return
        selected_name = self.shopWidget.currentItem().text()

        selected_amount = self.amountSpinBox.value()

        if selected_name == 'Sword':
            new_item = Weapon(selected_name, selected_amount, 12)
        elif selected_name == 'Shield':
            new_item = Armor(selected_name, selected_amount, 30)
        elif selected_name == 'Potion':
            new_item = Consumable(selected_name, selected_amount,15)

        self.inventory.add_item(new_item)
        self.refresh_display()

    #removes item to inv. dict.
    def remove_item(self) -> None:
        '''
        removes the item from the inventory window and checks if an item is selected.
        '''
        self.messageLabel.setText("")
        if self.shopWidget.currentItem() is None:
            self.messageLabel.setText("Select an item first to add or remove")
            return
        selected_name = self.shopWidget.currentItem().text()
        selected_amount = self.amountSpinBox.value()

        try:
            self.inventory.remove_item(selected_name,selected_amount)
        except ValueError as error:
            self.messageLabel.setText(str(error))
        self.refresh_display()

    def save_inventory(self) -> None:
        '''
        saves the inventory to a csv file named.
        '''
        inventory_name = self.inventoryNameLine.text()

        if inventory_name == '':
            self.messageLabel.setText("Enter a name for the inventory")
            return
        self.inventory.name = inventory_name
        self.inventory.save()
        self.messageLabel.setText(f'{inventory_name} saved')
        self.refresh_load_list()

    def new_inventory(self) -> None:
        '''
        clears the current inventory and makes a blank inventory sheet.
        '''
        inventory_name = self.inventoryNameLine.text()
        if inventory_name == '':
            self.messageLabel.setText("Enter a name for the inventory")
            return
        self.inventory = Inventory(inventory_name)
        self.refresh_display()
        self.messageLabel.setText(f'New inventory: {inventory_name}')


    #Shows available csv lists in the directory
    def refresh_load_list(self) -> None:
        '''
        Looks at csv files that are available to load to the inventory window.
        '''
        self.externalloadBox.clear()
        for filename in os.listdir('.'):
            if filename.endswith('.csv'):
                self.externalloadBox.addItem(filename.replace('.csv', ''))

    # looks at csv files that can be loaded (Made with AI)
    def load_inventory(self) -> None:
        '''
        Loads the inventory from the csv file. Checks if the file is missing or damaged.
        '''
        selected_name = self.externalloadBox.currentText()

        if selected_name == '':
            self.messageLabel.setText("No saved inventory to load in")
            return

        self.inventory.name = selected_name

        try:
            self.inventory.load()
        except (ValueError, IndexError, FileNotFoundError):
            self.messageLabel.setText('The selected file is missing or damaged')
            self.refresh_display()



        self.refresh_display()
        self.inventoryNameLine.setText(selected_name)
        self.messageLabel.setText(f'{selected_name} loaded')