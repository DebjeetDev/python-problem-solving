from abc import ABC, abstractmethod

# task - 1
# . Calculate Payment Processing Fee


class Payment(ABC):
    @abstractmethod
    def calculateFee(self, amount, rate):
        pass


class CardPayment(Payment):
    def calculateFee(self, amount, rate):
        # Implement this method.
        return (amount * rate) // 100


def calculatePaymentProcessingFee(amount, rate):
    # Create the required objects and return the result.
    card = CardPayment()
    return card.calculateFee(amount, rate)


# Task - 2
# Generate Bills for Multiple Utility Services


class UtilityBills(ABC):
    @abstractmethod
    def calculate_bill(self, quentity, rate):
        pass


class ElectricityService(UtilityBills):
    def calculate_bill(self, quentity, rate):
        return quentity * rate


class WaterService(UtilityBills):
    def calculate_bill(self, quentity, rate):
        return quentity * rate


class InternetService(UtilityBills):
    def calculate_bill(self, quentity, rate):
        return rate


def generateUtilityBills(
    electricityUnits, electricityRate, waterUnits, waterRate, internetFee
):
    # Create the required objects and return the result.
    electricity = ElectricityService()
    water = WaterService()
    internet = InternetService()

    elec_cost = electricity.calculate_bill(electricityUnits, electricityRate)
    water_cost = water.calculate_bill(waterUnits, waterRate)
    internet_cost = internet.calculate_bill(0, rate=internetFee)

    return elec_cost + water_cost + internet_cost


"""print(
    generateUtilityBills(
        electricityUnits=100,
        electricityRate=5,
        waterUnits=20,
        waterRate=3,
        internetFee=200,
    )
)
print(
    generateUtilityBills(
        electricityUnits=0,
        electricityRate=5,
        waterUnits=0,
        waterRate=3,
        internetFee=500,
    )
)"""

# task -4


class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailNotification(Notification):
    def send(self, message):
        return f"Email: {message}"


class SMSNotification(Notification):
    def send(self, message):
        return f"SMS: {message}"


class PushNotification(Notification):
    def send(self, message):
        # Implement this method.
        return f"Push: {message}"


def manageNotificationServices(message):
    # Create the required objects and return the result.
    results = []
    send_notification = [EmailNotification(), SMSNotification(), PushNotification()]
    for send_method in send_notification:
        results.append(send_method.send(message))


"""print(manageNotificationServices(message="CONGRATULATIONS, YOU HERE HIREDD ....."))
"""
