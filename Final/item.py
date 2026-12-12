


class Item:
    '''
    This is the parent class for all items.It has a name and a quantity associated with it.
    '''
    def __init__(self, name: str, quantity: int) -> None:
        '''
        Make an item with name and quantity.
        '''
        self.name = name
        self.quantity = quantity
        
    #abilities or functions added here

    #add amount
    def add_quantity(self, amount: int) -> None:
        '''
        Add a quantity to the item.It has a name and a quantity associated with it.
        '''
        self.quantity += amount
    #remove valid amount, cant remove more than what you have
    def remove_quantity(self, amount: int) -> None:
        '''
        Remove a quantity from the item.It has a name and a quantity associated with it.
        '''
        if amount > self.quantity:
            raise ValueError('!Removing too many items!')
        self.quantity -= amount






