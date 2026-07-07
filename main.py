# فایل اصلی main.py
from tkinter import *
from PL.mainForm import MainApp

screen=Tk()
screen.iconbitmap("images/my_icon.ico")
screen.geometry("1200x700+50+1")
screen.resizable(False, False)
screen.configure(bg="blue")
screen.title("آکادمی برنامه نویسی")
MainApp(screen)
screen.mainloop()