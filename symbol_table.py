class Symbol_Table:
    def __init__(self):
        self.symbols = {}
    
    # Insert key-value pair to the table/dictionary
    def insert_symbol(self, name, type):
        # if name in self.symbols:
        #     raise ValueError(f"Symbol {name} is already in the table")
        self.symbols[name] = {"type": type}

    # Get table pointer from key/name
    def lookup_symbol(self, name):
        return self.symbols.get(name, None)
    
    # Display Table in Terminal
    def display_table(self):
        print("Symbol Table:--------------------")
        print("{:<15} {:<10}".format("Name", "Type"))
        print("-" * 25)
        for name, info in self.symbols.items():
            print("{:<15} {:<10}".format(name, info["type"]))