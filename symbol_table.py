class Symbol_Table_Node:
    def __init__(self, name):
        self.name = name
        self.value = ""
        self.data_type = ""
        self.next = None


class Symbol_Table:
    def __init__(self):
        self.head = None

    # Insert key-value pair to the linked list
    def insert_symbol(self, name):
        if self.duplicate_sym(name):
            return
        new_node = Symbol_Table_Node(name)
        new_node.next = self.head
        self.head = new_node

    def duplicate_sym(self, name):
        current_node = self.head
        while current_node:
            if current_node.name == name:
                return True
            current_node = current_node.next
        return False

    # Get table pointer from key/name
    def lookup_symbol(self, name):
        current_node = self.head
        while current_node:
            if current_node.name == name:
                return current_node
            current_node = current_node.next
        return None

    # Display Table in Terminal
    def display_table(self):
        current_node = self.head
        print("--------Symbol Table-----------")
        print("{:<15} {:<15} {:<10}".format("Name", "Data Type", "Value"))
        print("-" * 25)
        while current_node:
            print("{:<15} {:<15} {:<10}".format(
                current_node.name, current_node.data_type, current_node.value))
            current_node = current_node.next
        print("-------------------------------\n")
