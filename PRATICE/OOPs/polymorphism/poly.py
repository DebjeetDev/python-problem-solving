# Task - 1
# Calculate Different Shipping Charges

# =============== Easy level ===================


class StandardDelivery:
    def calculate_charge(self, x):
        # Implement this calculation.
        return 50 + (10 * x)


class ExpressDelivery:
    def calculate_charge(self, x):
        return 100 + (20 * x)


def shippingCharges(kind, amount):
    # Select the appropriate object and call the common method.
    if kind == "standard":
        standard = StandardDelivery()
        return standard.calculate_charge(x=amount)
    if kind == "express":
        express = ExpressDelivery()
        return express.calculate_charge(x=amount)


# Task -2
# Calculate Different Employee Salaries


class FullTimeEmployee:
    def calculate_salary(self, x):
        # Implement this calculation.
        return x


class PartTimeEmployee:
    def calculate_salary(self, x):
        return x * 20


def employeeSalaries(kind, amount):
    # Select the appropriate object and call the common method.

    if kind == "full_time":
        full_time = FullTimeEmployee()
        return full_time.calculate_salary(amount)
    if kind == "part_time":
        part_time = PartTimeEmployee()
        return part_time.calculate_salary(amount)


# =============== Medium level===================
# Task - 3
# Process Multiple Payment Types


class UPIPayment:
    def calculate_total(self, x):
        # Implement this calculation.
        return x


class CardPayment:
    def calculate_total(self, x):
        return x + (x * 2) // 100


class CashPayment:
    def calculate_total(self, x):
        return x + 5


def paymentTotals(types, amounts):
    # Select the appropriate object and call the common method.
    results = []

    for p_type, amount in zip(types, amounts):
        t = p_type.lower()
        if t == "upi":
            payment = UPIPayment()
        elif t == "card":
            payment = CardPayment()
        elif t == "cash":
            payment = CashPayment()
        # Polymorphism in action: same method call for any payment object!
        results.append(payment.calculate_total(amount))

    return sum(results)


# Task - 4
# Calculate Total Earnings of Different Workers


class Worker:
    def calculate_salary(self, x):
        raise NotImplementedError


class PermanentWorker(Worker):
    """
    x -> monthly earn
    """

    def calculate_salary(self, x):
        # Implement this calculation.
        return x


class ContractWorker(Worker):
    """
    Here "x" means --> the number of days they work
    """

    def calculate_salary(self, x):
        return x * 500


class FreelanceWorker(Worker):
    """
    Here "x" means --> the number of tasks they finished
    """

    def calculate_salary(self, x):
        return x * 800


def workerEarnings(types, amounts):
    # Select the appropriate object and call the common method.
    results = []

    for w_type, amount in zip(types, amounts):
        w = w_type.lower()
        if w == "permanent":
            worker_earning = PermanentWorker()
        elif w == "contract":
            worker_earning = ContractWorker()
        elif w == "freelance":
            worker_earning = FreelanceWorker()

        results.append(worker_earning.calculate_salary(amount))

    return sum(results)


print(
    workerEarnings(
        types=["permanent", "contract", "freelance"], amounts=[100, 200, 300]
    )
)
