import random
import threading
import time
import asyncio
from datetime import datetime, timedelta

# ==============================================================================
# SECTION A: EASY (8 Marks)
# ==============================================================================

# --- Q1 & Q2: Class Creation, Constructor, Basic Method & Display ---
class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

    def apply_discount(self, percent):
        self.price -= self.price * (percent / 100)

    def display(self):
        print(f"ID: {self.pid} | Name: {self.name} | Price: ₹{self.price:.2f}")

    def __str__(self):
        return f"Product({self.pid}, {self.name}, ₹{self.price:.2f})"


# ==============================================================================
# SECTION B: MODERATE (20 Marks)
# ==============================================================================

# --- Q3: Getter, Setter & Encapsulation ---
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = 0            # Private attribute (Name Mangling)
        self.set_balance(balance)     # Validation enforced on creation

    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = amount


# --- Q4: Core Business Logic Implementation ---
class OrderItem:
    def __init__(self, item_name, unit_price, qty):
        self.item_name = item_name
        self.unit_price = unit_price
        self.qty = qty

    def calculate_total(self):
        subtotal = self.unit_price * self.qty
        # 18% GST if subtotal > 1000, else 5% GST
        tax = subtotal * 0.18 if subtotal > 1000 else subtotal * 0.05
        return subtotal + tax


# --- Q5: Container Class, Composition ("Has-A") & Delegation ---
class ShoppingCart:
    def __init__(self, customer):
        self.customer = customer
        self.items = []  # Composition: holds OrderItem objects

    def add_item(self, order_item):
        self.items.append(order_item)

    def grand_total(self):
        # Delegation: calls calculate_total() on each contained OrderItem
        return sum(item.calculate_total() for item in self.items)


# --- Q6: Exception Handling (try, except, else, finally, raise) ---
def process_withdrawal(account, raw_input):
    try:
        amount = float(raw_input)
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > account.get_balance():
            raise RuntimeError("Insufficient balance in account.")
        account.set_balance(account.get_balance() - amount)
    except ValueError as e:
        print("Input Error:", e)
    except RuntimeError as e:
        print("Transaction Error:", e)
    else:
        print(f"Withdrawal successful! Remaining balance: ₹{account.get_balance():.2f}")
    finally:
        print("Transaction session closed.")


# --- Q7: Module Usage (random, datetime, timedelta, @classmethod) ---
class Ticket:
    prefix = "TKT"

    def __init__(self, passenger, travel_date):
        self.ticket_id = f"{self.prefix}-{random.randint(1000, 9999)}"
        self.passenger = passenger
        self.issue_time = datetime.now()
        self.expiry_time = travel_date + timedelta(days=1)

    @classmethod
    def update_prefix(cls, new_prefix):
        cls.prefix = new_prefix

    def show_ticket(self):
        print(
            f"[{self.ticket_id}] Passenger: {self.passenger} | "
            f"Issued: {self.issue_time.strftime('%Y-%m-%d %H:%M')} | "
            f"Valid Till: {self.expiry_time.strftime('%Y-%m-%d')}"
        )


# ==============================================================================
# SECTION C: DIFFICULT (12 Marks)
# ==============================================================================

# --- Q8: Inheritance, super() & Method Overriding ---
class Employee:
    def __init__(self, emp_id, name, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.base_salary = base_salary

    def get_pay(self):
        return self.base_salary


class Manager(Employee):
    def __init__(self, emp_id, name, base_salary, bonus):
        super().__init__(emp_id, name, base_salary)  # Parent constructor
        self.bonus = bonus

    def get_pay(self):  # Method overriding
        return super().get_pay() + self.bonus


# --- Q9: Custom Exception, Operator Overloading & Class Method ---
class InvalidMarksError(Exception):
    pass


class Result:
    def __init__(self, student, marks):
        if not (0 <= marks <= 100):
            raise InvalidMarksError("Marks must be between 0 and 100.")
        self.student = student
        self.marks = marks

    def __add__(self, other):
        avg_marks = (self.marks + other.marks) / 2
        return Result(f"{self.student} & {other.student}", avg_marks)

    def __lt__(self, other):
        return self.marks < other.marks

    @classmethod
    def from_string(cls, record_str):
        name, score = record_str.split("-")
        return cls(name, float(score))

    def __str__(self):
        return f"Result({self.student}: {self.marks})"


# --- Q10 (Part A): Multithreading with Lock ---
available_seats = 5
seat_lock = threading.Lock()


def book_seat(user, seats_requested):
    global available_seats
    time.sleep(0.3)  # Simulates processing delay
    with seat_lock:
        if available_seats >= seats_requested:
            available_seats -= seats_requested
            print(f"[Thread] {user} booked {seats_requested} seat(s). Left: {available_seats}")
        else:
            print(f"[Thread] {user}: Not enough seats available.")


# --- Q10 (Part B): Asyncio Integration ---
async def fetch_microservice(service_name, delay):
    print(f"[Async] Calling {service_name}...")
    await asyncio.sleep(delay)
    return f"{service_name} OK"


async def run_async_tasks():
    results = await asyncio.gather(
        fetch_microservice("AuthService", 0.5),
        fetch_microservice("OrderService", 0.8),
        fetch_microservice("PaymentService", 0.4),
    )
    print("[Async] All responses:", results)


# ==============================================================================
# DRIVER CODE: EXECUTES & VERIFIES ALL Q1 - Q10
# ==============================================================================
if __name__ == "__main__":
    print("=== Q1 & Q2: Product Class ===")
    p1 = Product(101, "Mechanical Keyboard", 3500)
    p1.apply_discount(10)
    p1.display()

    print("\n=== Q3: Encapsulation & Validation ===")
    acc = BankAccount("Prasad", 5000)
    print(f"Account Owner: {acc.owner} | Balance: ₹{acc.get_balance()}")

    print("\n=== Q4 & Q5: Business Logic, Composition & Delegation ===")
    cart = ShoppingCart("Prasad")
    cart.add_item(OrderItem("Laptop Stand", 1200, 1))  # > 1000 -> 18% tax
    cart.add_item(OrderItem("USB Cable", 300, 2))      # <= 1000 -> 5% tax
    print(f"Cart Grand Total (with GST): ₹{cart.grand_total():.2f}")

    print("\n=== Q6: Exception Handling ===")
    process_withdrawal(acc, "1500")
    process_withdrawal(acc, "9000")

    print("\n=== Q7: random, datetime & @classmethod ===")
    Ticket.update_prefix("EXP")
    tkt = Ticket("Prasad", datetime.now() + timedelta(days=3))
    tkt.show_ticket()

    print("\n=== Q8: Inheritance & Method Overriding ===")
    mgr = Manager(201, "Rohan", 60000, 12000)
    print(f"Manager {mgr.name} Total Pay: ₹{mgr.get_pay()}")

    print("\n=== Q9: Custom Exception, Operator Overloading & @classmethod ===")
    r1 = Result("Prasad", 88)
    r2 = Result.from_string("Pranav-92")
    combined = r1 + r2
    print("Combined:", combined, "| Is r1 < r2?", r1 < r2)
    try:
        bad_result = Result("Test", 105)
    except InvalidMarksError as err:
        print("Custom Exception Caught:", err)

    print("\n=== Q10 (Part A): Multithreading with Lock ===")
    t1 = threading.Thread(target=book_seat, args=("User-A", 3))
    t2 = threading.Thread(target=book_seat, args=("User-B", 3))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    print("\n=== Q10 (Part B): Asyncio Concurrent Execution ===")
    asyncio.run(run_async_tasks())