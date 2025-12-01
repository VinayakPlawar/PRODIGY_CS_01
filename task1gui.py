import tkinter as tk
from tkinter import messagebox

def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char

    return result


def encrypt_text():
    message = message_entry.get()
    shift_value = shift_entry.get()

    if not shift_value.isdigit():
        messagebox.showerror("Error", "Shift must be a number!")
        return
    
    shift = int(shift_value)
    output = caesar_cipher(message, shift, "encrypt")
    result_box.delete("1.0", tk.END)
    result_box.insert("1.0", output)


def decrypt_text():
    message = message_entry.get()
    shift_value = shift_entry.get()

    if not shift_value.isdigit():
        messagebox.showerror("Error", "Shift must be a number!")
        return
    
    shift = int(shift_value)
    output = caesar_cipher(message, shift, "decrypt")
    result_box.delete("1.0", tk.END)
    result_box.insert("1.0", output)




root = tk.Tk()
root.title("Caesar Cipher - Encrypt & Decrypt")
root.geometry("650x400")
root.configure(bg="#F0F0F0")


root.rowconfigure(4, weight=1)
root.columnconfigure(0, weight=1)

title_label = tk.Label(root, text="Caesar Cipher Tool", font=("Arial", 18, "bold"), bg="#F0F0F0")
title_label.pack(pady=10)

frame = tk.Frame(root, bg="#F0F0F0")
frame.pack()

tk.Label(frame, text="Enter Message:", bg="#F0F0F0", font=("Arial", 12)).grid(row=0, column=0, sticky="w")
message_entry = tk.Entry(frame, width=40, font=("Arial", 12))
message_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(frame, text="Shift Value:", bg="#F0F0F0", font=("Arial", 12)).grid(row=1, column=0, sticky="w")
shift_entry = tk.Entry(frame, width=10, font=("Arial", 12))
shift_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")

encrypt_button = tk.Button(root, text="Encrypt", width=12, font=("Arial", 12), command=encrypt_text)
encrypt_button.pack(pady=5)

decrypt_button = tk.Button(root, text="Decrypt", width=12, font=("Arial", 12), command=decrypt_text)
decrypt_button.pack(pady=5)

tk.Label(root, text="Result:", bg="#F0F0F0", font=("Arial", 12)).pack()


result_box = tk.Text(root, font=("Arial", 12), height=6)
result_box.pack(fill="both", expand=True, padx=10, pady=5)

root.mainloop()
