from tkinter import *
from tkinter import messagebox
import random
import time
import copy

# ---------------- WINDOW ---------------- #

root = Tk()
root.title("Sudoku Game")
root.geometry("700x800")
root.configure(bg="#f2f2f2")
root.resizable(False, False)

# ---------------- COLORS ---------------- #

BG = "#f2f2f2"
BOARD = "#ffffff"
FIXED = "#000000"
USER = "#0044cc"
ERROR = "#ff0000"
SELECT = "#d9ecff"

# ---------------- PUZZLES ---------------- #

easy = [
[
[5,3,0,0,7,0,0,0,0],
[6,0,0,1,9,5,0,0,0],
[0,9,8,0,0,0,0,6,0],
[8,0,0,0,6,0,0,0,3],
[4,0,0,8,0,3,0,0,1],
[7,0,0,0,2,0,0,0,6],
[0,6,0,0,0,0,2,8,0],
[0,0,0,4,1,9,0,0,5],
[0,0,0,0,8,0,0,7,9]
]
]

medium = [
[
[0,0,0,2,6,0,7,0,1],
[6,8,0,0,7,0,0,9,0],
[1,9,0,0,0,4,5,0,0],
[8,2,0,1,0,0,0,4,0],
[0,0,4,6,0,2,9,0,0],
[0,5,0,0,0,3,0,2,8],
[0,0,9,3,0,0,0,7,4],
[0,4,0,0,5,0,0,3,6],
[7,0,3,0,1,8,0,0,0]
]
]

hard = [
[
[0,0,0,0,0,0,2,0,0],
[0,8,0,0,0,7,0,9,0],
[6,0,2,0,0,0,5,0,0],
[0,7,0,0,6,0,0,0,0],
[0,0,0,9,0,1,0,0,0],
[0,0,0,0,2,0,0,4,0],
[0,0,5,0,0,0,6,0,3],
[0,9,0,4,0,0,0,7,0],
[0,0,6,0,0,0,0,0,0]
]
]

board=[]
original=[]
solution=[]

entries=[]

# ---------------- SOLVER ---------------- #

def find_empty(b):
    for i in range(9):
        for j in range(9):
            if b[i][j]==0:
                return(i,j)
    return None

def valid(b,num,pos):

    r,c=pos

    for i in range(9):
        if b[r][i]==num and i!=c:
            return False

    for i in range(9):
        if b[i][c]==num and i!=r:
            return False

    boxx=c//3
    boxy=r//3

    for i in range(boxy*3,boxy*3+3):
        for j in range(boxx*3,boxx*3+3):
            if b[i][j]==num and (i,j)!=pos:
                return False

    return True

def solve(b):

    empty=find_empty(b)

    if not empty:
        return True

    r,c=empty

    for n in range(1,10):

        if valid(b,n,(r,c)):
            b[r][c]=n

            if solve(b):
                return True

            b[r][c]=0

    return False
# ---------------- GUI BOARD ---------------- #

title = Label(
    root,
    text="SUDOKU GAME",
    font=("Arial", 28, "bold"),
    bg=BG,
    fg="#003366"
)
title.pack(pady=10)


top_frame = Frame(root, bg=BG)
top_frame.pack()


difficulty = StringVar()
difficulty.set("Easy")


Label(
    top_frame,
    text="Difficulty:",
    font=("Arial",14),
    bg=BG
).grid(row=0,column=0,padx=10)


OptionMenu(
    top_frame,
    difficulty,
    "Easy",
    "Medium",
    "Hard"
).grid(row=0,column=1,padx=10)



# Sudoku board frame

board_frame = Frame(
    root,
    bg="black",
    bd=3
)

board_frame.pack(pady=20)



# Create 9x9 cells

for r in range(9):

    row=[]

    for c in range(9):

        e=Entry(
            board_frame,
            width=2,
            font=("Arial",22),
            justify="center",
            bg=BOARD,
            relief="solid"
        )

        padx=3 if c%3==0 else 1
        pady=3 if r%3==0 else 1


        e.grid(
            row=r,
            column=c,
            padx=padx,
            pady=pady
        )


        row.append(e)

    entries.append(row)



# ---------------- GAME VARIABLES ---------------- #

start_time=0
timer_running=False


timer_label=Label(
    root,
    text="Time : 00:00",
    font=("Arial",16,"bold"),
    bg=BG,
    fg="#333333"
)

timer_label.pack()



# ---------------- DISPLAY BOARD ---------------- #

def show_board():

    for r in range(9):
        for c in range(9):

            entries[r][c].delete(0,END)


            if board[r][c]!=0:

                entries[r][c].insert(
                    0,
                    board[r][c]
                )


                entries[r][c].config(
                    fg=FIXED,
                    bg="#dddddd"
                )

            else:

                entries[r][c].config(
                    fg=USER,
                    bg="white"
                )



# ---------------- READ USER BOARD ---------------- #

def get_user_board():

    temp=[]

    for r in range(9):

        row=[]

        for c in range(9):

            value=entries[r][c].get()


            if value=="":
                row.append(0)

            elif value.isdigit() and 1<=int(value)<=9:
                row.append(int(value))

            else:
                messagebox.showerror(
                    "Error",
                    "Enter numbers 1-9 only"
                )
                return None

        temp.append(row)


    return temp



# ---------------- TIMER ---------------- #

def update_timer():

    if timer_running:

        elapsed=int(time.time()-start_time)

        minutes=elapsed//60
        seconds=elapsed%60

        timer_label.config(
            text=f"Time : {minutes:02}:{seconds:02}"
        )


    root.after(
        1000,
        update_timer
    )

# ---------------- GAME FUNCTIONS ---------------- #

def load_game():

    global board, original, solution
    global start_time, timer_running


    if difficulty.get()=="Easy":
        board=copy.deepcopy(random.choice(easy))

    elif difficulty.get()=="Medium":
        board=copy.deepcopy(random.choice(medium))

    else:
        board=copy.deepcopy(random.choice(hard))


    original=copy.deepcopy(board)


    solution=copy.deepcopy(board)

    solve(solution)


    show_board()


    start_time=time.time()
    timer_running=True



def reset_game():

    global board

    board=copy.deepcopy(original)

    show_board()



def check_answer():

    user=get_user_board()

    if user is None:
        return


    mistakes=[]


    for r in range(9):

        for c in range(9):

            if user[r][c]!=0:

                if user[r][c]!=solution[r][c]:

                    mistakes.append((r,c))


    # highlight errors

    for r,c in mistakes:

        entries[r][c].config(
            bg="#ffcccc"
        )


    if len(mistakes)==0:

        if user==solution:

            messagebox.showinfo(
                "Congratulations",
                "You solved the Sudoku!"
            )

            global timer_running
            timer_running=False

        else:

            messagebox.showinfo(
                "Good!",
                "No mistakes so far."
            )


    else:

        messagebox.showerror(
            "Wrong",
            "Some numbers are incorrect."
        )



def give_hint():

    empty=[]


    for r in range(9):

        for c in range(9):

            if entries[r][c].get()=="":
                empty.append((r,c))


    if empty:

        r,c=random.choice(empty)


        entries[r][c].insert(
            0,
            solution[r][c]
        )

        entries[r][c].config(
            fg="#009900"
        )

    else:

        messagebox.showinfo(
            "Hint",
            "No empty cells!"
        )



def solve_game():

    display=copy.deepcopy(solution)

    for r in range(9):

        for c in range(9):

            entries[r][c].delete(
                0,
                END
            )

            entries[r][c].insert(
                0,
                display[r][c]
            )

            entries[r][c].config(
                fg="#008000"
            )



# ---------------- BUTTONS ---------------- #

button_frame=Frame(
    root,
    bg=BG
)

button_frame.pack(pady=15)



Button(
    button_frame,
    text="New Game",
    width=12,
    font=("Arial",12,"bold"),
    bg="#3399ff",
    fg="white",
    command=load_game
).grid(row=0,column=0,padx=5)



Button(
    button_frame,
    text="Check",
    width=12,
    font=("Arial",12,"bold"),
    bg="#33aa33",
    fg="white",
    command=check_answer
).grid(row=0,column=1,padx=5)



Button(
    button_frame,
    text="Hint",
    width=12,
    font=("Arial",12,"bold"),
    bg="#ff9900",
    fg="white",
    command=give_hint
).grid(row=0,column=2,padx=5)



Button(
    button_frame,
    text="Solve",
    width=12,
    font=("Arial",12,"bold"),
    bg="#9933cc",
    fg="white",
    command=solve_game
).grid(row=0,column=3,padx=5)



Button(
    button_frame,
    text="Reset",
    width=12,
    font=("Arial",12,"bold"),
    bg="#cc3333",
    fg="white",
    command=reset_game
).grid(row=0,column=4,padx=5)



# Start timer and first game

update_timer()

load_game()


root.mainloop()
