from item import Item

class Armor(Item):
    '''
    Armor class has name, quantity and defense associated with it.
    '''
    def __init__(self, name: str, quantity: int, defense: int) -> None:
        '''
        makes a Armor Item with the given name and quantity and defense.
        '''
        super().__init__(name, quantity)
        self.defense = defense

    def to_row(self) -> list:
        '''
        returns the Armor Item with the given name and quantity and defense to save to csv file.
        '''
        return ['armor', self.name, self.quantity, self.defense]