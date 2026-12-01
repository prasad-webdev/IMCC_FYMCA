class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right

    def inorder(self, rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data, end=" ")
            self.inorder(rt.right)

    def find_minmax(self, rt):
        temp = rt
        while temp.left:
            temp = temp.left
        print("Lowest score:", temp.data)
        temp = rt
        while temp.right:
            temp = temp.right
        print("Highest score:", temp.data)

    def count_above(self, rt, limit):
        if rt is None:
            return 0
        else:
            cnt = 0
            if rt.data > limit:
                cnt = 1
            return cnt + self.count_above(rt.left, limit) + self.count_above(rt.right, limit)

    def search(self, key):
        temp = self.root
        while temp:
            if temp.data == key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        return False

    def get_successor(self, temp):
        temp = temp.right
        while temp.left:
            temp = temp.left
        return temp

    def del_node(self, rt, val):
        if rt is None:
            return rt
        if val < rt.data:
            rt.left = self.del_node(rt.left, val)
        elif val > rt.data:
            rt.right = self.del_node(rt.right, val)
        else:
            if rt.left is None:
                return rt.right
            if rt.right is None:
                return rt.left
            succ = self.get_successor(rt)
            rt.data = succ.data
            rt.right = self.del_node(rt.right, succ.data)
        return rt

    def total(self, rt):
        if rt is None:
            return 0
        return rt.data + self.total(rt.left) + self.total(rt.right)

    def count(self, rt):
        if rt is None:
            return 0
        return 1 + self.count(rt.left) + self.count(rt.right)


b1 = BST()
scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
for x in scores:
    b1.insert(Node(x))

print("Scores in ascending order:")
b1.inorder(b1.root)
print()

b1.find_minmax(b1.root)
print("Above 50:", b1.count_above(b1.root, 50))

if b1.search(67):
    print("Score found")
else:
    print("Score not found")

b1.root = b1.del_node(b1.root, 67)
print("After deleting 67:")
b1.inorder(b1.root)
print()

avg = b1.total(b1.root) / b1.count(b1.root)
print("Average:", avg)