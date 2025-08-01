# 🎮 Simple Rock Paper Scissors Game using Python & Tkinter

import tkinter as tk
import random

# This function decides who wins
def play(player_choice):
    # Computer randomly picks one option
    computer_choice = random.choice(["Rock", "Paper", "Scissors"])
    
    # Start with a basic result
    result = ""
    
    # Check who wins
    if player_choice == computer_choice:
        result = "It's a tie!"
    elif (player_choice == "Rock" and computer_choice == "Scissors") or \
         (player_choice == "Paper" and computer_choice == "Rock") or \
         (player_choice == "Scissors" and computer_choice == "Paper"):
        result = "You win!"
    else:
        result = "Computer wins!"
    
    # Show the result on screen
    final_result.set(f"You chose: {player_choice}\nComputer chose: {computer_choice}\n{result}")

# 🖼️ Let's build the GUI now
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("400x300")
root.config(bg="lightcyan")

# Title
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 16, "bold"), bg="lightcyan")
title.pack(pady=15)

# Buttons for player to choose
button_frame = tk.Frame(root, bg="lightcyan")
button_frame.pack()

tk.Button(button_frame, text="🪨 Rock", width=10, font=("Arial", 12), command=lambda: play("Rock")).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="📄 Paper", width=10, font=("Arial", 12), command=lambda: play("Paper")).grid(row=0, column=1, padx=10)
tk.Button(button_frame, text="✂️ Scissors", width=10, font=("Arial", 12), command=lambda: play("Scissors")).grid(row=0, column=2, padx=10)

# Result label
final_result = tk.StringVar()
result_label = tk.Label(root, textvariable=final_result, font=("Arial", 12), bg="lightcyan", justify="center")
result_label.pack(pady=30)

# Start the game window
root.mainloop()
