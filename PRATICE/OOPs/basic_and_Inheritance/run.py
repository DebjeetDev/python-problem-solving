# what i do today :
class Person:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def get_contact(self):
        return f"{self.name} | {self.phone}"


class Employes(Person):
    def __init__(self, name, phone, employeeId):
        super().__init__(name, phone)
        self.employeeId = employeeId

    def details(self):
        return f"{super().get_contact()} | {self.employeeId}"


def generateEmployeeContactDetails(name: str, phone: str, employeeId: str) -> str:
    # Create the required object and return the result.
    gen_employes = Employes(name, phone, employeeId)

    return gen_employes.details()


print(
    generateEmployeeContactDetails(name="Asha", phone="985674125", employeeId="EMP001")
)


class Vehicle:
    def __init__(self, batteryCapacity):
        # Initialize the required attributes.
        self.batteryCapacity = batteryCapacity

    def getCapacity(self):
        return self.batteryCapacity


class ElectricScooter(Vehicle):
    def __init__(self, batteryCapacity, efficiency):
        # Initialize the required attributes.
        super().__init__(batteryCapacity)
        self.efficiency = efficiency

    def range(self):
        Range = super().getCapacity() * self.efficiency
        return int(Range)


def calculateElectricScooterRange(batteryCapacity: int, efficiency: int) -> int:
    # Create the required object and return the result.
    scooterRange = ElectricScooter(batteryCapacity, efficiency)
    return scooterRange.range()


print(calculateElectricScooterRange(batteryCapacity=3, efficiency=40))


class Course:
    def __init__(self, price):
        # Initialize the required attributes.
        self.price = price

    def getPrice(self):
        return self.price


class RecordedCourse(Course):
    def __init__(self, price, discountPercent):
        # Initialize the required attributes.
        super().__init__(price)
        self.discountPercent = discountPercent

    def finalPrice(self):
        final_price = super().getPrice() * (100 - self.discountPercent) // 100

        return final_price


def calculateOnlineCoursePrice(price: int, discountPercent: int) -> int:
    # Create the required object and return the result.
    course = RecordedCourse(price, discountPercent)
    return course.finalPrice()


print(calculateOnlineCoursePrice(price=10000, discountPercent=20))
print(calculateOnlineCoursePrice(price=5000, discountPercent=100))
