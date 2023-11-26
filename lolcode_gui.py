import os
import tkinter as tk
from tkinter import filedialog
from tokenizer import Lexical_Analyzer

file_path = ""
filename = ""


def run_program(filename):
    lexer = Lexical_Analyzer(filename)
    if 'Invalid' in lexer.tokens:
        print("Unknown keyword")
    # lolcode = la.read_program(filename)
    # lolcode = la.scan_code(lolcode)
    # print(lolcode)
    # lexer.tokenize()
    # lexer.display_tokens()


def open_file():
    global filename, file_path

    fp = filedialog.askopenfilename(title="Select a file", filetypes=[
        ("LOL files", "*.lol"), ("All files", "*.*")])

    if fp:
        with open(fp, 'r') as file:
            filename = os.path.basename(fp)
            file_path = fp

            content = file.read()
            text.delete(1.0, tk.END)
            text.insert(tk.END, content)
            header_label.config(text=filename)
            root.title(f"LOL CODE Interpreter - {fp}")


def save_file():
    global file_path, filename

    with open(file_path, 'w') as file:
        file.write(text.get(1.0, tk.END))

    run_program(filename)
    # insert run function after saving


# Create the main window
root = tk.Tk()
root.title("File Viewer")

# Create a header frame
header_frame = tk.Frame(root)
header_frame.pack(pady=10)

# Create a header label
header_label = tk.Label(header_frame, text=file_path)
header_label.pack(side=tk.LEFT)

# Create an "Open File" button in the same line
open_button = tk.Button(header_frame, text="Open File", command=open_file)
open_button.pack(side=tk.LEFT, padx=10)

# Create a Text widget for displaying and editing the file content
text = tk.Text(root, wrap="word", width=40, height=20)
text.pack(padx=10, pady=10)

# Create a "Save" button to save the edited content
save_button = tk.Button(
    root, text="Run", command=save_file)
save_button.pack(side=tk.RIGHT, padx=5)

# Run the Tkinter event loop
root.mainloop()
