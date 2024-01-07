class Print_Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Print_List:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def is_empty(self):
        return self.head is None

    def insert_value(self, value):
        new_node = Print_Node(value)
        if self.tail is None:
            self.head = self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node
        
    def display_printQueue(self):
        current_node = self.head
        print("--------Printing Queue---------")
        while current_node:
            print(current_node.value)
            current_node = current_node.next
        print("-------------------------------\n")