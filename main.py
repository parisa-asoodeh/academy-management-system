# فایل اصلی main.py
from tkinter import *
from PL.mainForm import MainApp

screen=Tk()
screen.geometry("1900x980+1+5")
screen.configure(bg="blue")
screen.title("آکادمی برنامه نویسی")
MainApp(screen)
screen.mainloop()