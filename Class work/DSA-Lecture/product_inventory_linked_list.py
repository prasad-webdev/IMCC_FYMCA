class Node:
    def __init__(self, pid, name, qty, price):
        self.pid = pid
        self.name = name
        self.qty = qty
        self.price = price
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, new_node):
        temp = self.head
        if temp:
            while temp.next:
                temp = temp.next
            temp.next = new_node
        else:
            self.head = new_node

    def display(self):
        temp = self.head
        while temp:
            print(temp.pid, temp.name, temp.qty, temp.price)
            temp = temp.next

    def search(self, pid):
        temp = self.head
        while temp:
            if temp.pid == pid:
                print("Product found:", temp.name, temp.qty, temp.price)
                return temp
            temp = temp.next
        print("Product not found")
        return None

    def update(self, pid, qty):
        temp = self.head
        while temp:
            if temp.pid == pid:
                temp.qty = qty
                print("Quantity updated")
                return
            temp = temp.next
        print("Product not found")

    def delete(self, pid):
        temp = self.head
        prev = None
        while temp:
            if temp.pid == pid:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                temp = None
                print("Product deleted")
                return
            prev = temp
            temp = temp.next
        print("Product not found")

    def highest_price(self):
        temp = self.head
        if temp is None:
            print("List is empty")
            return
        high = temp
        while temp:
            if temp.price > high.price:
                high = temp
            temp = temp.next
        print("Highest price:", high.name, high.price)

    def below_limit(self, limit):
        temp = self.head
        while temp:
            if temp.qty < limit:
                print(temp.pid, temp.name, temp.qty)
            temp = temp.next


list1 = LinkedList()
list1.append(Node(101, "Pen", 20, 10))
list1.append(Node(102, "Book", 5, 50))
list1.append(Node(103, "Bag", 8, 500))
list1.display()
list1.search(102)
list1.update(102, 25)
list1.delete(101)
list1.highest_price()
list1.below_limit(10)