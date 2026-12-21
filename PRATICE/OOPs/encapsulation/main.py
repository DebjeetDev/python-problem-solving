class GiftCard:
    def __init__(self, initialBalance):
        # Initialize private state.
        self.__initialBalance = initialBalance

    def refund(self, amount):
        # Implement this method.
        # ignore
        if amount <= 0:
            raise ValueError("Purchase quantity must be greater than zero.")
        self.__initialBalance += amount

    def purchase(self, amount):
        # Implement this method.
        # ignore
        if amount >= self.__initialBalance:
            raise ValueError(
                "Insufficient balance: purchase quantity exceeds current balance"
            )
        self.__initialBalance -= amount

    def getBalance(self):
        # Implement this method.
        return self.__initialBalance


def manageDigitalGiftCard(initialBalance: int, operations: list[list[int]]) -> int:
    # Create an object and use its methods.
    giftcard = GiftCard(initialBalance)

    for op_type, amount in operations:
        if op_type == 1:
            giftcard.refund(amount)
            print(giftcard.getBalance())  # 60 + 10 = 70
        if op_type == 2:
            giftcard.purchase(amount)
            print(giftcard.getBalance())  # 60

    return giftcard.getBalance()


"""print(manageDigitalGiftCard(initialBalance=100, operations=[[2, 40], [1, 10]]))"""


class LaundryCard:
    def __init__(self, initialTokens):
        # Initialize private state.
        self.__initialTokens = initialTokens

    def recharge(self, amount):
        # Implement this method.
        if amount <= 0:
            return
        self.__initialTokens += amount

    def wash(self, amount):
        # Implement this method.
        if amount >= self.__initialTokens:
            return
        self.__initialTokens -= amount

    def getTokens(self):
        # Implement this method.
        return self.__initialTokens


def manageSecureLaundryCard(initialTokens: int, operations: list[list[int]]) -> int:
    # Create an object and use its methods.
    laundrycard = LaundryCard(initialTokens)

    for op_type, amount in operations:
        if op_type == 1:
            laundrycard.recharge(amount)
        if op_type == 2:
            laundrycard.wash(amount)

    return laundrycard.getTokens()


"""print(manageSecureLaundryCard(initialTokens=10, operations=[[1, 5], [2, 4]]))"""
