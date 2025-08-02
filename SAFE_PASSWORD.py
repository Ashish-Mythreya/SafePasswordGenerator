import random
import string
import tkinter as tk
import pyperclip


window = tk.Tk()
window.title("SAFE PASSWORD")
window.geometry("400x450")
window.resizable(True,True)
window.config(bg='#3498db')


title_label = tk.Label(text="🔒SAFE PASSWORD", font=("Arial", 40), bg='#3498db', fg='Green')
title_label.pack(pady=20)

length_label = tk.Label(text="Password Length:",font=("Arial",24),bg='#3498db', fg='white')
length_label.pack(pady=20)

length_entry = tk.Entry(width=20)
length_entry.pack(pady=15)

password_label = tk.Label(text="",font=("Arial",20), bg='#3498db', fg='white')
password_label.pack(pady=20)

strength_label = tk.Label(text="",font=("Arial",20), bg='#3498db', fg='Gold')
strength_label.pack(pady=15)


def generate_password():
    
    length = int(length_entry.get())

    
    if length <= 4:
        password_label.config(text="Minimum length of the password should not be less than 5 characters",font=("Arial",20),fg="Red")
        strength_label.config(text="")
        return

    
    characters = string.ascii_letters + string.digits + string.punctuation

    
    password = ''.join(random.choices(characters, k=length))

    
    has_symbol = any(char in string.punctuation for char in password)
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)

    
    while not (has_symbol and has_upper and has_lower and has_digit):
        password = ''.join(random.choices(characters, k=length))
        has_symbol = any(char in string.punctuation for char in password)
        has_upper = any(char.isupper() for char in password)
        has_lower = any(char.islower() for char in password)
        has_digit = any(char.isdigit() for char in password)

    
    password_label.config(text=password)
    strength = assess_password_strength(password)
    strength_label.config(text=f"Password Strength: {strength}")



def assess_password_strength(password):
    
    length_criteria = len(password) >= 10
    length_criteria2 = len(password) >= 8
    length_criteria3 = len(password) == 7
    symbol_criteria = any(char in string.punctuation for char in password)
    upper_criteria = any(char.isupper() for char in password)
    lower_criteria = any(char.islower() for char in password)
    digit_criteria = any(char.isdigit() for char in password)

    
    if length_criteria and symbol_criteria and upper_criteria and lower_criteria and digit_criteria:
        return " ⭐⭐⭐⭐ Very Strong"
    elif length_criteria2 and (symbol_criteria or upper_criteria or lower_criteria or digit_criteria):
        return " ⭐⭐⭐ Strong"
    elif length_criteria3 and (symbol_criteria or upper_criteria or lower_criteria or digit_criteria):
        return " ⭐⭐ Medium"
    else:
        return " ⭐ Weak"
        strength_label = tk.Label(text="", bg='#34495e', fg='Red')

def copy_to_clipboard():
    
    password = password_label.cget("text")

    
    pyperclip.copy(password)


password_db = {}

copy_button = tk.Button(text=" 🗇 Copy to Clipboard",font=("Arial",20), bg='#2ecc71', fg='white', command=copy_to_clipboard)
copy_button.pack(pady=15)

generate_button = tk.Button(text=" 💡 Generate Password",font=("Arial",20), bg='#db7734', fg='white', command=generate_password)
generate_button.pack(pady=15)

window.mainloop()