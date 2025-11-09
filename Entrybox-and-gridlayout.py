# step1: import tkinter module
from tkinter import *

# step2: gui interaction
window = Tk()

# step3: adding inputs
window.title("Adarsh")
window.geometry("250x50")

label1 = Label(window, text="Hello world")
label2 = Label(window, text="Welcome to HackerRank")

e1 = Entry(window, width=20,borderwidth = 5)
e2 = Entry(window, width=20,borderwidth = 5)

label1.grid(row=0, column=1)
label2.grid(row=1, column=1)
e1.grid(row=0, column=2)
e2.grid(row=1, column=2)
# step4: mainloop
window.mainloop()
