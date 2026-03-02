import tkinter as tk
import random
import string
from tkinter import messagebox

def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            messagebox.showwarning("Warning", "Length must be greater than 0")
            return
    except ValueError:
        messagebox.showwarning("Warning", "Enter a valid number")
        return

    choice = complexity_var.get()

    if choice == "Letters Only":
        characters = string.ascii_letters
    elif choice == "Letters + Numbers":
        characters = string.ascii_letters + string.digits
    else:
        characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    result_var.set(password)


# ---- GUI Setup ----
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x350")
root.configure(bg="#f0f8ff")

# Title
title = tk.Label(root, text="🔐 Password Generator",
                 font=("Arial", 18, "bold"),
                 bg="#4a7abc", fg="white", pady=10)
title.pack(fill="x")

# Length
tk.Label(root, text="Enter Password Length:",
         bg="#f0f8ff", font=("Arial", 12)).pack(pady=10)

length_entry = tk.Entry(root, font=("Arial", 12))
length_entry.pack()

# Complexity Options
complexity_var = tk.StringVar()
complexity_var.set("Letters Only")

tk.Label(root, text="Select Complexity:",
         bg="#f0f8ff", font=("Arial", 12)).pack(pady=10)

options = ["Letters Only", "Letters + Numbers", "Letters + Numbers + Symbols"]
dropdown = tk.OptionMenu(root, complexity_var, *options)
dropdown.config(bg="#17a2b8", fg="white", font=("Arial", 10))
dropdown.pack()

# Generate Button
tk.Button(root, text="Generate Password",
          bg="#28a745", fg="white",
          font=("Arial", 12, "bold"),
          command=generate_password).pack(pady=20)

# Result
result_var = tk.StringVar()
result_entry = tk.Entry(root, textvariable=result_var,
                        font=("Arial", 12),
                        justify="center")
result_entry.pack(pady=10, ipadx=10, ipady=5)

root.mainloop()