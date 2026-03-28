from tkinter import*
from tkinter import messagebox

window = Tk()
window.geometry("200x200")

def msg():
    messagebox.showwarning("alert","there is a virus in your computer")

button = Button(window, text="scan for virus", command=msg)
button.place(x=50, y = 50)

window.mainloop()