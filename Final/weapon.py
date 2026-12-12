from item import Item
# weapon subclass for item that inherits from item

class Weapon(Item):
    '''
    a child to the Item class. Has name and quantity and damage attributes.
    '''
    def __init__(self, name: str, quantity: int, damage: int) -> None:
        '''
        make a weapon item with name and quantity and damage attributes.
        '''
        super().__init__(name, quantity)
        self.damage = damage

    def to_row(self) -> list:
        '''
        returns the order we want the csv file to be saved in.
        '''
        return ['weapon', self.name, self.quantity, self.damage]