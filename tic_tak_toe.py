import tkinter as tk
from tkinter import messagebox 

def check_winner():
    global winner
    for i in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:
        if buttons[i[0]]['text'] == buttons[i[1]]['text'] == buttons[i[2]]['text'] != "":
            buttons[i[0]].config(bg='green')
            buttons[i[1]].config(bg='green')
            buttons[i[2]].config(bg='green')
            winner = True
            messagebox.showinfo("Game Over", f"{buttons[i[0]]['text']} wins!")
            root.quit()

def on_click(i):
    if buttons[i]['text'] == "" and not winner:
        buttons[i]['text'] = current_player
        check_winner()
        if not winner:
            toggle_player()

def toggle_player():
    global current_player
    current_player = 'O' if current_player == 'X' else 'X'
    label.config(text=f"Current Player: {current_player}")

root = tk.Tk()
root.title("Tic Tac Toe")

buttons = [tk.Button(root, text="", font='Arial 20', width=5, height=2,
     command=lambda i=i: on_click(i)) for i in range(9)]

for i, button in enumerate(buttons):
    button.grid(row=i//3, column=i%3)

current_player = 'X'
winner = False

label = tk.Label(root, text=f"Current Player: {current_player}", font='Arial 14')
label.grid(row=3, column=0, columnspan=3)

root.mainloop()