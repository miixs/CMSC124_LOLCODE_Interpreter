import os
import copy
import tkinter as tk
from tkinter import Menu, filedialog, font, scrolledtext, messagebox
from lexical_analyzer import Lexical_Analyzer
from syntax_analyzer import parse
from symbol_table import Symbol_Table
from print_list import Print_List

file_path = ""
filename = ""


def show_output(printQ):
    current = printQ.head
    while current:
        gui_output.insert(
            tk.END, f'{current.value}\n'
        )
        current = current.next

# def show_success():
#     gui_output.insert(
#         tk.END, f"\n\tSource code successfully parsed"
#     )


def show_errors_lexeme(token, type, line):
    gui_output.insert(
        tk.END, f"\t{type} token in line: {line}\n\t   --> {token}\n")


def show_errors_syntax(token):
    gui_output.insert(
        tk.END, f"\tError in line: {token[0][2]}\n\t   --> {token[0][0]}\n\tMight be {token[1]}")


def run_program(filename):
    gui_output.delete(1.0, tk.END)
    text_widgets[1].delete(1.0, tk.END)
    text_widgets[2].delete(1.0, tk.END)
    isfunc = 0
    lexemes = Lexical_Analyzer(filename)
    symtable = Symbol_Table()
    printQ = Print_List()
    variables = lexemes.variables
    lexemes.save_tokens()
    lexemes.remove_comments()
    if (handle_errors_lexeme(lexemes)):
        return -1

    # Symbol Table PART 1 : Lexical Analysis -- Create an entry for each identifier encountered + IT
    for token in lexemes.tokens:
        symbol_name = token[0]
        symbol_type = token[1]

        symtable.insert_symbol("IT", "Actual")

        match symbol_type:
            case "Identifier":
                if isfunc == 0:  # NOT INSIDE FUNCTION
                    if symbol_name in variables:
                        symbol_param = "Actual"
                    else:
                        symbol_param = "Loop"
                    symtable.insert_symbol(symbol_name, symbol_param)
                else:  # INSIDE FUNCTION
                    symbol_param = "Formal"
                    symtable.insert_symbol(symbol_name, symbol_param)
            case "Start_Function_Statement":
                isfunc = 1
            case "End_Function_Statement":
                isfunc = 0

    # will only show lexemes if syntax is correct
    isParsed = parse(copy.deepcopy(lexemes), symtable, printQ, gui_output, root)
    print("isparsed:", isParsed)
    if isParsed == None:
        show_lexemes(lexemes)
        symtable.display_table()
        printQ.display_printQueue()
        # show_output(printQ)
        show_symtable(symtable)
    else:
        handle_errors_syntax(printQ, isParsed)


def open_file():
    global filename, file_path

    fp = filedialog.askopenfilename(title="Select a file", filetypes=[
        ("LOL files", "*.lol"), ("All files", "*.*")])

    if fp:
        with open(fp, 'r') as file:
            filename = os.path.basename(fp)
            file_path = fp

            content = file.read()
            text_widgets[0].delete(1.0, tk.END)
            # removes currently open lexemes from GUI
            text_widgets[1].delete(1.0, tk.END)
            text_widgets[2].delete(1.0, tk.END)
            text_widgets[0].insert(tk.END, content)
            code_label.config(text=filename)
            root.title(f"LOL CODE Interpreter - {fp}")


def save_file():
    global file_path, filename

    with open(file_path, 'w') as file:
        file.write(text_widgets[0].get(1.0, tk.END))

    run_program(file_path)
    # insert run function after saving


def show_lexemes(lexemes):
    text_widgets[1].delete(1.0, tk.END)
    for token in lexemes.tokens:
        if (token[1] == 'Newline') | (token[1] == 'Whitespace'):
            continue
        if (token[1] == 'Comment'):
            lexeme = token[0].replace("\n", " ")
        else:
            lexeme = token[0]
        classification = '-' + token[1].replace("_", " ") + '-'
        print_token = "{:<15} {:<25} \n".format(
            lexeme, classification)
        text_widgets[1].insert(tk.END, print_token)


def show_symtable(symtable):
    text_widgets[2].delete(1.0, tk.END)
    show_node = symtable.head
    while show_node:
        if show_node.type not in ["Function", "Formal"]:
            print_node = "{:<15} {:<15} {:<10}\n".format(
                show_node.name, show_node.data_type, show_node.value)
            text_widgets[2].insert(tk.END, print_node)
        show_node = show_node.next

    # show in gui all the nodes in symbol table


def handle_errors_lexeme(lexemes):
    has_errors = 0
    # gui_output.delete(1.0, tk.END)
    if ('Invalid' in [b for (a, b, c) in lexemes.tokens]):
        has_errors = 1
        text_widgets[1].delete(1.0, tk.END)
        gui_output.insert(tk.END, "Error in interpreting token\n")
        gui_output.insert(tk.END, "Tracing error...\n")
        gui_output.insert(tk.END, f'File "{file_path}"\n')
        [show_errors_lexeme(a, b, c)
         for (a, b, c) in lexemes.tokens if b == "Invalid"]
    return has_errors


def handle_errors_syntax(printQ, token):
    # gui_output.delete(1.0, tk.END)
    text_widgets[1].delete(1.0, tk.END)
    show_output(printQ)
    gui_output.insert(tk.END, "Error in interpreting token\n")
    gui_output.insert(tk.END, "Tracing error...\n")
    gui_output.insert(tk.END, f'File "{file_path}"\n')
    show_errors_syntax(token)


# main window
root = tk.Tk()
root.title("LOL CODE Intepreter")

# code name alongside open file button
code_frame = tk.Frame(root)
code_frame.grid(row=0, column=0, columnspan=1, pady=10)
code_label = tk.Label(code_frame, text=filename)
code_label.grid(row=0, column=0, columnspan=1, pady=10)
open_button = tk.Button(code_frame, text="Open File", command=open_file)
open_button.grid(row=0, column=0, columnspan=1, pady=10)
# IMPLEMENT ^

# lexemes window
# create a menubar
menubar = Menu(root)
root.config(menu=menubar)

# create the file_menu
file_menu = Menu(
    menubar,
    tearoff=0
)

# add menu items to the File menu
file_menu.add_command(label='Open', command=open_file)

# add Exit menu item
file_menu.add_command(
    label='Exit',
    command=root.destroy
)

# add the File menu to the menubar
menubar.add_cascade(
    label="File",
    menu=file_menu
)

# create the Help menu
help_menu = Menu(
    menubar,
    tearoff=0
)

help_menu.add_command(label='About...')

# add the Help menu to the menubar
menubar.add_cascade(
    label="Help",
    menu=help_menu
)

# app title
header_frame = tk.Frame(root)
header_frame.grid(row=0, column=0, columnspan=1, pady=10)
header_label = tk.Label(header_frame, text=filename)
header_label.grid(row=0, column=0, columnspan=1, pady=10)

# source code
src_frame = tk.Frame(root)
src_frame.grid(row=0, column=0, columnspan=1, pady=10)
src_label = tk.Label(src_frame, text="Source Code")
src_label.grid(row=0, column=0, columnspan=1, pady=10)

# lexemes
lexemes_frame = tk.Frame(root)
lexemes_frame.grid(row=0, column=1, columnspan=1, pady=10)
lexemes_label = tk.Label(lexemes_frame, text="Lexemes")
lexemes_label.grid(row=0, column=1, columnspan=1, pady=10)

# symbol table
symboltable_frame = tk.Frame(root)
symboltable_frame.grid(row=0, column=2, columnspan=1, pady=10)
symboltable_label = tk.Label(symboltable_frame, text="Symbol Table")
symboltable_label.grid(row=0, column=2, columnspan=1, pady=10)

# Create an "Open File" button in the same line
# open_button = tk.Button(header_frame, text="Open File", command=open_file)
# open_button.grid(row=0, column=0, columnspan=1, pady=10)

# three text fields in one row
text_widgets = []
for i in range(3):
    if i == 0:
        text_widget = scrolledtext.ScrolledText(
            root, wrap="word", width=40, height=20)
        text_widget.grid(row=1, column=i, padx=5, pady=10)
        text_widgets.append(text_widget)
    else:
        text_widget = scrolledtext.ScrolledText(
            root, wrap="word", width=40, height=20)
        text_widget.grid(row=1, column=i, padx=5, pady=10)
        text_widgets.append(text_widget)

# Create a "Save" button to save the edited content
run_button = tk.Button(
    root, text="ANALYZE", command=save_file)
run_button.grid(row=2, column=0, columnspan=3, stick='ew', padx=30, pady=10)

Desired_font = font.Font(
    family="Arial",
    size=17,
)

# output field
gui_output = tk.Text(root, wrap='word', width=87, height=10)
gui_output.grid(row=3, columnspan=3, padx=10, pady=20)

# Run the Tkinter event loop
src_label.configure(font=Desired_font)
lexemes_label.configure(font=Desired_font)
symboltable_label.configure(font=Desired_font)
text_widgets
root.mainloop()
