# class Product:
#     def __init__(self, pid, name, price):
#         self.pid = pid
#         self.name = name
#         self.price = price

#     def apply_discount(self, percent):
#         self.price -= self.price * (percent / 100)

#     def display(self):
#         print(f"ID: {self.pid} | Name: {self.name} | Price: Rs.{self.price:.2f}")

#     # def __str__(self):
#     #     return f"Product({self.pid}, {self.name}, Rs.{self.price:.2f})"


# # Q2: Object Creation & Method Execution
# p1 = Product(101, "Mechanical Keyboard", 3500)
# p1.apply_discount(10)
# p1.display()




# Q3: Getter, Setter & Encapsulation
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = 0
        self.set_balance(balance)  # Enforces validation during creation

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = amount


# Driver code to test Q3
acc = BankAccount("Prasad", 5000)
print(f"Owner: {acc.owner} | Initial Balance: ₹{acc.get_balance()}")

acc.set_balance(7500)
print(f"Updated Balance: ₹{acc.get_balance()}")

# Testing negative balance validation
try:
    acc.set_balance(-100)
except ValueError as e:
    print("Validation Caught:", e)