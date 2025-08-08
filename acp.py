import tkinter as tk
from tkinter import messagebox
import random

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock-Paper-Scissors")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Initialize scores
        self.user_score = 0
        self.computer_score = 0
        
        # Create GUI elements
        self.create_widgets()
        
    def create_widgets(self):
        # Title label
        self.title_label = tk.Label(self.root, text="Rock-Paper-Scissors", font=("Arial", 20, "bold"))
        self.title_label.pack(pady=20)
        
        # Score display
        self.score_frame = tk.Frame(self.root)
        self.score_frame.pack(pady=10)
        
        self.user_score_label = tk.Label(self.score_frame, text=f"You: {self.user_score}", font=("Arial", 14))
        self.user_score_label.pack(side=tk.LEFT, padx=20)
        
        self.computer_score_label = tk.Label(self.score_frame, text=f"Computer: {self.computer_score}", font=("Arial", 14))
        self.computer_score_label.pack(side=tk.RIGHT, padx=20)
        
        # Choice buttons
        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(pady=30)
        
        self.rock_btn = tk.Button(self.button_frame, text="Rock", font=("Arial", 14), 
                                  width=10, command=lambda: self.play("rock"))
        self.rock_btn.pack(pady=5)
        
        self.paper_btn = tk.Button(self.button_frame, text="Paper", font=("Arial", 14), 
                                   width=10, command=lambda: self.play("paper"))
        self.paper_btn.pack(pady=5)
        
        self.scissors_btn = tk.Button(self.button_frame, text="Scissors", font=("Arial", 14), 
                                      width=10, command=lambda: self.play("scissors"))
        self.scissors_btn.pack(pady=5)
        
        # Result display
        self.result_label = tk.Label(self.root, text="", font=("Arial", 14))
        self.result_label.pack(pady=20)
        
        # Computer choice display
        self.computer_choice_label = tk.Label(self.root, text="", font=("Arial", 12))
        self.computer_choice_label.pack(pady=10)
        
        # Reset button
        self.reset_btn = tk.Button(self.root, text="Reset Game", font=("Arial", 12), 
                                  command=self.reset_game)
        self.reset_btn.pack(pady=20)
    
    def play(self, user_choice):
        # Computer makes random choice
        choices = ["rock", "paper", "scissors"]
        computer_choice = random.choice(choices)
        
        # Display computer's choice
        self.computer_choice_label.config(text=f"Computer chose: {computer_choice.capitalize()}")
        
        # Determine the winner
        if user_choice == computer_choice:
            result = "It's a tie!"
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            result = "You win!"
            self.user_score += 1
        else:
            result = "Computer wins!"
            self.computer_score += 1
        
        # Update the result and scores
        self.result_label.config(text=result)
        self.user_score_label.config(text=f"You: {self.user_score}")
        self.computer_score_label.config(text=f"Computer: {self.computer_score}")
        
        # Check if someone reached 5 points
        if self.user_score == 5 or self.computer_score == 5:
            winner = "You" if self.user_score == 5 else "Computer"
            messagebox.showinfo("Game Over", f"{winner} won the game!")
            self.reset_game()
    
    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.user_score_label.config(text=f"You: {self.user_score}")
        self.computer_score_label.config(text=f"Computer: {self.computer_score}")
        self.result_label.config(text="")
        self.computer_choice_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()