import tkinter as tk
from tkinter import ttk
from password_checker import check_password


def analyze():

    password = password_entry.get()

    if not password:
        clear_password()
        strength_label.config(
            text="Please enter a password.",
            fg="red"
        )
        return

    try:
        results = check_password(password)
    except OSError:
        clear_password()
        strength_label.config(
            text="Unable to read common_passwords.txt",
            fg="red"
        )
        return

    strength = results["strength"]

    colors = {
        "Weak": "red",
        "Moderate": "orange",
        "Strong": "green",
        "Very Strong": "darkgreen"
    }

    levels = {
        "Weak": 25,
        "Moderate": 50,
        "Strong": 75,
        "Very Strong": 100
    }

    strength_label.config(
        text="Password Strength: " + strength,
        fg=colors[strength]
    )

    strength_bar["value"] = levels[strength]

    details = (
        f"Password Length: {results['length']}\n"
        f"Uppercase Letters: {yes_no(results['uppercase'])}\n"
        f"Lowercase Letters: {yes_no(results['lowercase'])}\n"
        f"Numbers: {yes_no(results['numbers'])}\n"
        f"Special Characters: {yes_no(results['special'])}\n"
        f"Common Password: {yes_no(results['common'])}\n"
        f"Predictable Pattern: {yes_no(results['pattern'])}"
    )

    analysis_label.config(text=details)

    feedback = "\n".join(
        results["recommendations"]
    )

    feedback_label.config(text=feedback)


def yes_no(value):

    if value:
        return "Yes"
    else:
        return "No"


def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide Password")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show Password")


def clear_password():

    password_entry.delete(0, tk.END)
    password_entry.config(show="*")

    show_button.config(text="Show Password")
    strength_label.config(text="")
    analysis_label.config(text="")
    feedback_label.config(text="")

    strength_bar["value"] = 0

    password_entry.focus_set()


window = tk.Tk()

window.title("Password Strength Checker")
window.geometry("550x700")
window.minsize(500, 650)


title = tk.Label(
    window,
    text="Password Strength Checker",
    font=("Arial", 22, "bold")
)

title.pack(pady=20)


description = tk.Label(
    window,
    text="Evaluate the security of your password.",
    font=("Arial", 12)
)

description.pack(pady=5)


tk.Label(
    window,
    text="Enter your password:"
).pack(pady=5)


password_entry = tk.Entry(
    window,
    show="*",
    width=35,
    font=("Arial", 14)
)

password_entry.pack(pady=10)


show_button = tk.Button(
    window,
    text="Show Password",
    command=toggle_password
)

show_button.pack(pady=5)


check_button = tk.Button(
    window,
    text="Check Password",
    command=analyze
)

check_button.pack(pady=5)


clear_button = tk.Button(
    window,
    text="Clear Password",
    command=clear_password
)

clear_button.pack(pady=5)


# Password strength rating
strength_label = tk.Label(
    window,
    text="",
    font=("Arial", 16, "bold")
)

strength_label.pack(pady=10)


# Password strength indicator
strength_bar = ttk.Progressbar(
    window,
    length=300,
    maximum=100,
    mode="determinate"
)

strength_bar.pack(pady=5)


# Password analysis heading
tk.Label(
    window,
    text="Password Analysis",
    font=("Arial", 14, "bold")
).pack(pady=10)


# Password analysis results
analysis_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    justify="left"
)

analysis_label.pack()


# Recommendations heading
tk.Label(
    window,
    text="Recommendations",
    font=("Arial", 14, "bold")
).pack(pady=10)


# Password recommendations
feedback_label = tk.Label(
    window,
    text="",
    wraplength=450,
    justify="left",
    font=("Arial", 11)
)

feedback_label.pack()


privacy_label = tk.Label(
    window,
    text="Passwords are processed locally and not saved.",
    font=("Arial", 10)
)

privacy_label.pack(side="bottom", pady=15)

window.bind("<Return>", lambda event: analyze())


password_entry.focus_set()


window.mainloop()
