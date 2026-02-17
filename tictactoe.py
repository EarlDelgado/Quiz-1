import tkinter as tk
from tkinter import messagebox

# --- 1. SETUP AND INITIALIZATION ---
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("1000x900")

current_player = "X"
board = [""] * 9  # Tracking the 9 positions
buttons = []      # Storing button objects to update them later

# --- 2. GAME LOGIC ---
def check_winner():
    # Winning combinations: 3 rows, 3 columns, 2 diagonals
    win_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # Columns
        (0, 4, 8), (2, 4, 6)             # Diagonals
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

# --- 3. BUTTON CLICK EVENT ---
def on_click(index):
    global current_player
    
    # Only allow a move if the cell is empty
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
            # Switch turn: If X, change to O. If O, change to X.
            current_player = "O" if current_player == "X" else "X"

# --- 4. BUILDING THE UI (Refined for 800x500) ---
# This tells the root window to give all 3 rows and columns equal expandable space
for i in range(3):
    root.grid_rowconfigure(i, weight=1)
    root.grid_columnconfigure(i, weight=1)

for i in range(9):
    # We remove 'width' and 'height' so 'sticky' can take over the size
    btn = tk.Button(root, text="", font=("Arial", 40, "bold"), 
                    command=lambda i=i: on_click(i))
    
    # sticky="nsew" stretches the button to fill the North, South, East, and West
    btn.grid(row=i // 3, column=i % 3, sticky="nsew", padx=5, pady=5)
    buttons.append(btn)

# --- 5. START THE GAME ---
root.mainloop()