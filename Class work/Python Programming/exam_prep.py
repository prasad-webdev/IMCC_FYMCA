class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

    def apply_discount(self, percent):
        self.price -= self.price * (percent / 100)

    def display(self):
        print(f"ID: {self.pid} | Name: {self.name} | Price: Rs.{self.price:.2f}")

    # def __str__(self):
    #     return f"Product({self.pid}, {self.name}, Rs.{self.price:.2f})"


# Q2: Object Creation & Method Execution
p1 = Product(101, "Mechanical Keyboard", 3500)
p1.apply_discount(10)
p1.display()