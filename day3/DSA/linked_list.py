class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def reverse_linked_list(self):
        previous = None
        current = self

        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        return previous


first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third

new_head = Node.reverse_linked_list(first)

current = new_head

while current is not None:
    print(current.data)
    current = current.next
