from item import Item

class Consumable(Item):
    '''
    Consumable Item that has name, quantity and heal associated with it.
    '''
    def __init__(self, name: str, quantity: int, heal: int) -> None:
        '''
        makes a new Consumable object with name, quantity and heal.
        '''
        super().__init__(name, quantity)
        self.heal = heal

    def to_row(self) -> list:
        '''
        returns the consumable item order to be saved in csv file.
        '''
        return ['consumable', self.name, self.quantity, self.heal]