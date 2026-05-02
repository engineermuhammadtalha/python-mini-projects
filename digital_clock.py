from tkinter import *
from time import strftime

root = Tk()
root.title("Digital Clock")
root.geometry("500x200")
root.configure(bg="black")

time_label = Label(root, font=("Arial", 60), bg="black", fg="cyan")
time_label.pack()

date_label = Label(root, font=("Arial", 20), bg="black", fg="white")
date_label.pack()

def update_all():
    time_label.config(text=strftime('%I:%M:%S %p'))
    date_label.config(text=strftime('%A, %d %B %Y'))  # e.g. "Monday, 13 October 2025"
    root.after(1000, update_all)

update_all()
root.mainloop()
