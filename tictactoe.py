import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("1000x900")

current_player = "X"
board = [""] * 9  
buttons = []


def check_winner():
    
    win_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), 
        (0, 3, 6), (1, 4, 7), (2, 5, 8), 
        (0, 4, 8), (2, 4, 6)             
    ]
    
    for combo in win_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] != "":
            return True
    return False

def check_draw():
    return "" not in board

def reset_game():
    global current_player, board
    current_player = "X"
    board = [""] * 9
    for button in buttons:
        button.config(text="")


def on_click(index):
    global current_player
    
    
    if board[index] == "":
        board[index] = current_player
        buttons[index].config(text=current_player)
        
        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_game()
        elif check_draw():
            messagebox.showinfo("Game Over", "It's a draw!")
            reset_game()
        else:
            
            current_player = "O" if current_player == "X" else "X"


for i in range(3):
    root.grid_rowconfigure(i, weight=1)
    root.grid_columnconfigure(i, weight=1)

for i in range(9):

    btn = tk.Button(root, text="", font=("Arial", 40, "bold"), 
                    command=lambda i=i: on_click(i))
    
    
    btn.grid(row=i // 3, column=i % 3, sticky="nsew", padx=5, pady=5)
    buttons.append(btn)


root.mainloop()
