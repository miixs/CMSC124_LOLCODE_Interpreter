import tkinter as tk


def update_button_width():
    button_width = root.winfo_width() // 10  # Adjust the factor as needed
    my_button.config(width=button_width)


root = tk.Tk()
root.title("Dynamic Button Width Example")

# Create a button with dynamic width
my_button = tk.Button(root, text="Click Me")
my_button.pack(pady=20)

# Bind the button width update function to the window resize event
root.bind("<Configure>", lambda event: update_button_width())

# Initial button width update
update_button_width()

root.mainloop()
