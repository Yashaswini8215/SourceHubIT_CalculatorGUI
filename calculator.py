import tkinter as tk

# --- Functions ---
def click(event):
    global expression
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = eval(expression)
            expression = str(result)
            screen_var.set(expression)
        except Exception:
            screen_var.set("Error")
            expression = ""
    elif text == "C":
        expression = ""
        screen_var.set(expression)
    else:
        expression += text
        screen_var.set(expression)

# --- Main GUI ---
root = tk.Tk()
root.title("Calculator")
root.geometry("350x500")
root.config(bg="#2C3E50")  # dark background
root.resizable(False, False)

expression = ""
screen_var = tk.StringVar()

# Display Screen
screen = tk.Entry(
    root, textvar=screen_var, font="lucida 25 bold",
    bd=8, relief="sunken", justify="right", bg="#ECF0F1"
)
screen.pack(fill="x", ipadx=8, padx=10, pady=20)

# Buttons Layout
button_frame = tk.Frame(root, bg="#2C3E50")
button_frame.pack()

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"]
]

button_colors = {
    "C": "#E74C3C",   # red
    "=": "#27AE60",   # green
    "+": "#2980B9", "-": "#2980B9", "*": "#2980B9", "/": "#2980B9",  # blue
}

for row in buttons:
    row_frame = tk.Frame(button_frame, bg="#2C3E50")
    row_frame.pack(pady=5)
    for text in row:
        color = button_colors.get(text, "#34495E")  # default gray-blue
        b = tk.Button(
            row_frame, text=text, font="lucida 18 bold",
            width=5, height=2, bg=color, fg="white",
            activebackground="#1ABC9C", activeforeground="black",
            relief="raised", bd=4
        )
        b.pack(side="left", padx=5, pady=5)
        b.bind("<Button-1>", click)

root.mainloop()
