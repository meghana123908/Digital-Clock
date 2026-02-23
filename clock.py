from tkinter import *
import time

root = Tk()
root.title("Digital Clock")

def clock():
    current_time = time.strftime("%H:%M:%S")
    label.config(text=current_time)
    label.after(1000, clock)

label = Label(root, font=("Arial", 40), bg="black", fg="white")
label.pack(anchor="center")

clock()
root.mainloop()