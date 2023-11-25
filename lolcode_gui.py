import os
import tkinter as tk
from tkinter import filedialog


file_path = ""


def open_file():
    fp = filedialog.askopenfilename(title="Select a file", filetypes=[
        ("Text files", "*.txt"), ("All files", "*.*")])

    if fp:
        with open(fp, 'r') as file:
            content = file.read()
            text.delete(1.0, tk.END)
            text.insert(tk.END, content)
            filename = os.path.basename(fp)
            header_label.config(text=filename)
            root.title(f"File Viewer - {fp}")

    global file_path
    file_path = fp


def save_file(file_path):
    with open(file_path, 'w') as file:
        file.write(text.get(1.0, tk.END))
        root.title(f"File Viewer - {file_path}")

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
    root, text="Run", command=lambda: save_file(file_path))
save_button.pack(side=tk.RIGHT, padx=5)

# Run the Tkinter event loop
root.mainloop()
