class Functions_Node:
    def __init__(self, name):
        self.name = name
        self.data_type = ""
        self.args = []
        self.lexemes = []
        self.returned = False
        self.next = None

class Functions:
    def __init__(self):
        self.head = None

    # Insert function node
    def insert_fxn(self, name):
        if self.duplicate_fxn(name):
            return
        new_node = Functions_Node(name)
        new_node.next = self.head
        self.head = new_node

    def duplicate_fxn(self, name):
        current_node = self.head
        while current_node:
            if current_node.name == name:
                return True
            current_node = current_node.next
        return False

    # Get pointer from function name
    def lookup_fxn(self, name):
        current_node = self.head
        while current_node:
            if current_node.name == name:
                return current_node
            current_node = current_node.next
        return None