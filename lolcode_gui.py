import os
import copy
import tkinter as tk
from tkinter import filedialog
from lexical_analyzer import Lexical_Analyzer
from sa import parse

file_path = ""
filename = ""


def show_errors_lexeme(token, type, line):
    gui_output.insert(
        tk.END, f"\t{type} token in line: {line}\n\t   --> {token}\n")


def show_errors_syntax(token):
    gui_output.insert(
        tk.END, f"\tError in line: {token[2]}\n\t   --> {token[0]}\n")


def update_button_width():
    button_width = root.winfo_width() // 10  # Adjust the factor as needed
    run_button.config(width=button_width)


def run_program(filename):
    lexemes = Lexical_Analyzer(filename)
    if (handle_errors_lexeme(lexemes)):
        return -1
    # syntax = Syntax_Analyzer(lexemes)
    isParsed = parse(copy.deepcopy(lexemes))
    print("isparsed:", isParsed)
    if isParsed == 'END':
        show_lexemes(lexemes)
    else:
        handle_errors_syntax(isParsed)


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
            text_widgets[0].insert(tk.END, content)
            code_label.config(text=filename)
            root.title(f"LOL CODE Interpreter - {fp}")


def save_file():
    global file_path, filename

    with open(file_path, 'w') as file:
        file.write(text_widgets[0].get(1.0, tk.END))

    run_program(filename)
    # insert run function after saving


def show_lexemes(lexemes):
    text_widgets[1].delete(1.0, tk.END)
    for token in lexemes.tokens:
        if (token[1] == 'Newline') | (token[1] == 'Whitespace'):
            continue
        classification = token[1].replace("_", " ")
        print_token = "{:<15} {:<25}".format(
            token[0], classification)
        text_widgets[1].insert(tk.END, print_token)


def handle_errors_lexeme(lexemes):
    has_errors = 0
    gui_output.delete(1.0, tk.END)
    if ('Invalid' in [b for (a, b, c) in lexemes.tokens]):
        has_errors = 1
        text_widgets[1].delete(1.0, tk.END)
        gui_output.insert(tk.END, "Error in interpreting token\n")
        gui_output.insert(tk.END, "Tracing error...\n")
        gui_output.insert(tk.END, f'File "{file_path}"\n')
        [show_errors_lexeme(a, b, c)
         for (a, b, c) in lexemes.tokens if b == "Invalid"]
    return has_errors


def handle_errors_syntax(token):
    gui_output.delete(1.0, tk.END)
    text_widgets[1].delete(1.0, tk.END)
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

# lexemes window
lexemes_frame = tk.Frame(root)
lexemes_frame.grid(row=0, column=1, columnspan=1, pady=10)
lexemes_label = tk.Label(lexemes_frame, text="Lexemes")
lexemes_label.grid(row=0, column=1, columnspan=1, pady=10)

# symbol table window
symboltable_frame = tk.Frame(root)
symboltable_frame.grid(row=0, column=2, columnspan=1, pady=10)
symboltable_label = tk.Label(symboltable_frame, text="Symbol Table")
symboltable_label.grid(row=0, column=2, columnspan=1, pady=10)


# three text fields in one row
text_widgets = []
for i in range(3):
    if i == 0:
        text_widget = tk.Text(root, wrap="word", width=40, height=20)
        text_widget.grid(row=1, column=i, padx=10, pady=10)
        text_widgets.append(text_widget)
    else:
        text_widget = tk.Text(root, wrap="word", width=40, height=20)
        text_widget.grid(row=1, column=i, padx=10, pady=10)
        text_widgets.append(text_widget)

# run button
run_button = tk.Button(
    root, text="Run", command=save_file)
run_button.grid(row=2, column=0, columnspan=3, padx=10, pady=10)

# output field
gui_output = tk.Text(root, wrap='word', width=120, height=10)
gui_output.grid(row=3, columnspan=3, padx=10, pady=10)

# Run the Tkinter event loop
root.bind("<Configure>", lambda event: update_button_width())
update_button_width()
root.mainloop()
