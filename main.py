import math
from tkinter import *

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
rep=0
timer=None
# ---------------------------- TIMER RESET ------------------------------- #
def reset_pomodoro():
    global rep
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    timer_label["text"]="Timer"
    check_label["text"]=""
    rep=0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global rep
    rep+=1
    work_sec=WORK_MIN*60
    short_brk_sec=SHORT_BREAK_MIN*60
    long_brk_sec=LONG_BREAK_MIN*60
    if rep%8==0:
        window.attributes("-topmost", True)
        count_down(long_brk_sec)
        timer_label["text"] = "Break"
        timer_label["fg"] = RED
    elif rep%2==0:
        window.attributes("-topmost", True)
        count_down(short_brk_sec)
        timer_label["text"] = "Break"
        timer_label["fg"] = PINK
    else:
        timer_label["text"]="Work"
        timer_label["fg"]=GREEN
        count_down(work_sec)


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    global rep
    minutes= math.floor(count/60)
    seconds= count%60
    if seconds<10:
        seconds="0"+str(seconds)
    if minutes<10:
        minutes="0"+str(minutes)
    canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")
    if count>0:
        global timer
        timer=window.after(1000, count_down, count-1)
    else:
        start_timer()
        if rep%2==0:
            check_label.config(text=check_label["text"]+"✔")


# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("Pomodoro Timer")
window.config(padx=100, pady=50, bg=YELLOW)


canvas=Canvas(width=200,height=224, bg=YELLOW, highlightthickness=0)
tomato_pic=PhotoImage(file="tomato.png")
canvas.create_image(100,112, image=tomato_pic)
timer_text=canvas.create_text(100,130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1,row=1)

timer_label=Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 50))
timer_label.grid(column=1,row=0)

start_button=Button(text="Start", highlightthickness=0, highlightbackground=YELLOW, command=start_timer)
start_button.grid(column=0, row=2)

reset_button=Button(text="Reset", highlightthickness=0, highlightbackground=YELLOW, command=reset_pomodoro)
reset_button.grid(column=2,row=2)

check_label=Label(text="",fg=GREEN, bg=YELLOW)
check_label.grid(column=1,row=3)

window.mainloop()