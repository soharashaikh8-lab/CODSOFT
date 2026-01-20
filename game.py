import tkinter as tk
import random

def play(user_choice):
    global user_score, computer_score

    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)

    user_label.config(text=f"Your Choice: {user_choice}")
    computer_label.config(text=f"Computer Choice: {computer_choice}")

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Scissors" and computer_choice == "Paper") or
        (user_choice == "Paper" and computer_choice == "Rock")
    ):
        result = "You Win!"
        user_score += 1
    else:
        result = "You Lose!"
        computer_score += 1

    result_label.config(text=result)
    score_label.config(
        text=f"Score  You: {user_score}   Computer: {computer_score}"
    )

def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    user_label.config(text="Your Choice:")
    computer_label.config(text="Computer Choice:")
    result_label.config(text="Make your move!")
    score_label.config(text="Score  You: 0   Computer: 0")

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x450")
root.configure(bg="#2c3e50")

user_score = 0
computer_score = 0

# Title
tk.Label(
    root,
    text="Rock Paper Scissors",
    font=("Arial", 20, "bold"),
    bg="#2c3e50",
    fg="white"
).pack(pady=15)

# Instructions
tk.Label(
    root,
    text="Choose one option below",
    font=("Arial", 12),
    bg="#2c3e50",
    fg="white"
).pack()

# Buttons
btn_frame = tk.Frame(root, bg="#2c3e50")
btn_frame.pack(pady=20)

tk.Button(
    btn_frame, text="Rock", width=10, height=2,
    bg="#3498db", fg="white", font=("Arial", 12),
    command=lambda: play("Rock")
).grid(row=0, column=0, padx=10)

tk.Button(
    btn_frame, text="Paper", width=10, height=2,
    bg="#e67e22", fg="white", font=("Arial", 12),
    command=lambda: play("Paper")
).grid(row=0, column=1, padx=10)

tk.Button(
    btn_frame, text="Scissors", width=10, height=2,
    bg="#9b59b6", fg="white", font=("Arial", 12),
    command=lambda: play("Scissors")
).grid(row=0, column=2, padx=10)

# Result area
user_label = tk.Label(root, text="Your Choice:", bg="#2c3e50", fg="white", font=("Arial", 12))
user_label.pack(pady=5)

computer_label = tk.Label(root, text="Computer Choice:", bg="#2c3e50", fg="white", font=("Arial", 12))
computer_label.pack(pady=5)

result_label = tk.Label(
    root, text="Make your move!",
    font=("Arial", 16, "bold"),
    bg="#2c3e50", fg="#1abc9c"
)
result_label.pack(pady=15)

score_label = tk.Label(
    root, text="Score  You: 0   Computer: 0",
    font=("Arial", 12),
    bg="#2c3e50", fg="white"
)
score_label.pack(pady=10)

# Reset button
tk.Button(
    root, text="Reset Game",
    bg="#c0392b", fg="white",
    font=("Arial", 12),
    command=reset_game
).pack(pady=20)

root.mainloop()
