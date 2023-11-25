import tkinter as tk
from tkinter import filedialog


def open_file():
    file_path = filedialog.askopenfilename(title="Select a file", filetypes=[
                                           ("Text files", "*.txt"), ("All files", "*.*")])

    if file_path:
        with open(file_path, 'r') as file:
            content = file.read()
            text.delete(1.0, tk.END)
            text.insert(tk.END, content)
            root.title(f"File Viewer - {file_path}")


def save_file(file_path):
    with open(file_path, 'w') as file:
        file.write(text.get(1.0, tk.END))
        root.title(f"File Viewer - {file_path}")


# Create the main window
root = tk.Tk()
root.title("File Viewer")

# Create a Text widget for displaying and editing the file content
text = tk.Text(root, wrap="word", width=40, height=20)
text.pack(padx=10, pady=10)

# Create an "Open" button to open a file
open_button = tk.Button(root, text="Open File", command=open_file)
open_button.pack(side=tk.LEFT, padx=5)

# Create a "Save" button to save the edited content
save_button = tk.Button(
    root, text="Save", command=lambda: save_file("edited_text.txt"))
save_button.pack(side=tk.RIGHT, padx=5)

# Run the Tkinter event loop
root.mainloop()
