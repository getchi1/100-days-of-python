from itertools import count
from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)
    canvas.itemconfig(countdown_text, text="00:00")
    timer_label.config(text="Timer", fg=GREEN, bg=YELLOW)
    check_label.config(text="")
    global reps
    reps = 0
# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps += 1

    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        # if it's 8th long break rep
        counter(long_break_sec)
        timer_label.config(text="Break", fg=RED, bg=YELLOW)
    elif reps % 2 == 0:
        # if it's 2nd/4th/6th break rep
        counter(short_break_sec)
        timer_label.config(text="Break", fg=PINK, bg=YELLOW)
    else:
        # it's 1st/3rd/5th/7th rep
        counter(work_sec)
        timer_label.config(text="Work", fg=GREEN, bg=YELLOW)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def counter(count):
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"
    canvas.itemconfig(countdown_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, counter, count-1)
    else:
        start_timer()
        marks = ""
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            marks += "✔"
        check_label.config(text=marks)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

#Canvas widget to place image
canvas = Canvas(width=210, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(103, 112, image=tomato_img)
canvas.grid(row=1, column=1)
countdown_text = canvas.create_text(103, 130, text="00:00", font=(FONT_NAME, 20, "bold"))

# def update_label():
#     if reps % 8 == 0:
#         timer_label = Label(text="Break", fg=RED, bg=YELLOW, font=(FONT_NAME, 25, "bold"))
#         timer_label.grid(row=0, column=1)
#     elif reps % 2 == 0:
#         timer_label = Label(text="Break", fg=PINK, bg=YELLOW, font=(FONT_NAME, 25, "bold"))
#         timer_label.grid(row=0, column=1)
#     else:
timer_label = Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 25, "bold"))
timer_label.grid(row=0, column=1)

start_button = Button(text="Start", command=start_timer, highlightthickness=0)
start_button.grid(row=2, column=0)

check_label = Label(fg=GREEN, bg=YELLOW)
check_label.grid(row=3, column=1)

reset_button = Button(text="Reset", highlightthickness=0, command=reset_timer)
reset_button.grid(row=2, column=2)

#text="✔"

window.mainloop()