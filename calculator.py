import tkinter as tk

def press(key):
    if key == "=":
        try:
            display.set(eval(display.get()))
        except:
            display.set("Error")
    elif key == "C":
        display.set("")
    else:
        display.set(display.get() + key)

root = tk.Tk()
root.title("Calculator")
root.geometry("320x420")
root.configure(bg="#2c3e50")

# Display
display = tk.StringVar()
entry = tk.Entry(
    root,
    textvariable=display,
    font=("Arial", 22),
    justify="right",
    bg="#ecf0f1",
    bd=10
)
entry.pack(fill="x", padx=10, pady=15)

# Button frame
frame = tk.Frame(root, bg="#2c3e50")
frame.pack()

buttons = [
    ("7", "#34495e"), ("8", "#34495e"), ("9", "#34495e"), ("/", "#e67e22"),
    ("4", "#34495e"), ("5", "#34495e"), ("6", "#34495e"), ("*", "#e67e22"),
    ("1", "#34495e"), ("2", "#34495e"), ("3", "#34495e"), ("-", "#e67e22"),
    ("0", "#34495e"), (".", "#34495e"), ("=", "#27ae60"), ("+", "#e67e22"),
    ("C", "#c0392b")
]

row = col = 0
for text, color in buttons:
    btn = tk.Button(
        frame,
        text=text,
        width=5,
        height=2,
        font=("Arial", 16),
        bg=color,
        fg="white",
        activebackground="#95a5a6",
        command=lambda t=text: press(t)
    )
    btn.grid(row=row, column=col, padx=5, pady=5)

    col += 1
    if col == 4:
        col = 0
        row += 1

root.mainloop()
