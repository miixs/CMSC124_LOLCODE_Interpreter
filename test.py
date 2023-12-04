import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-green")

root = ctk.CTk()
root.geometry("650x900")

def lexer():
    print("Test")


frame = ctk.CTkFrame(master = root)
frame.pack(pady=30, padx=75, fill="both", expand=True)

label = ctk.CTkLabel(master=frame, text="Lexical Analyzer")
label.pack(pady=12, padx=10)

entry1 = ctk.CTkEntry(master=frame, placeholder_text="Lexemes")
entry1.pack(pady=12, padx=10)

entry2 = ctk.CTkEntry(master=frame, placeholder_text="Symbol Table", show="*")
entry2.pack(pady=12, padx=10)

button = ctk.CTkButton(master=frame, text="Login", command=lexer)
button.pack(pady=12, padx=10)

checkbox = ctk.CTkCheckBox(master=frame, text="Agree to Conditions")
checkbox.pack(pady=12, padx=10)

root.mainloop()