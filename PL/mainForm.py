# لایه mainForm
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import font
from PL.langForm import LanguageForm
from PL.ostadform import OstadForm
from PL.studentform import StudForm
from PL.sabtenamform import SabtenamForm
from PL.gozaresh_form import GozareshForm


class MainApp:
    dic={
        "bg":"#242423",
        "fg":"#F5CB5C",
        "width":18,
        "height":3
    }
    def __init__(self,screen):
        self.master=screen
        self.mainfont=font.Font(family="B Nazanin",size=16,weight="bold")
        self.Create_Widget()
        self.style=ttk.Style()
        self.style.configure("Treeview",font=("B Nazanin",14))
        self.style.configure("Treeview.Heading",font=("B Titr",16,"bold"))
        self.style.configure("Treeview",rowheight=35)
        self.style.map("Treeview",background=[("selected","#F5CB5C")],foreground=[("selected","#242423")])

    def Create_Widget(self):
        self.mainframe=Frame(self.master,bg="#CFDBD5")
        self.mainframe.pack(fill=BOTH,expand=True)
        self.menuframe=Frame(self.mainframe,bg="#F5CB5C",width=250)
        self.menuframe.pack(fill=Y,side=LEFT)
        self.menuframe.pack_propagate(False)
        self.contentframe=Frame(self.mainframe,bg="#242423")
        self.contentframe.pack(side=RIGHT,expand=True,fill=BOTH)

        btnzaban=Button(self.menuframe,text="ثبت زبان ها",**MainApp.dic,font=self.mainfont,command=self.showLang).pack(fill=X,padx=10,pady=10)
        btnostad = Button(self.menuframe, text="ثبت اساتید", **MainApp.dic, font=self.mainfont,command=self.showostad).pack(fill=X, padx=10,pady=10)
        btnstud = Button(self.menuframe, text="ثبت دانشجو", **MainApp.dic, font=self.mainfont,command=self.showstud).pack(fill=X, padx=10,pady=10)
        btnsabtenam = Button(self.menuframe, text="ثبت نام", **MainApp.dic, font=self.mainfont,command=self.showSabtenam).pack(fill=X, padx=10,pady=10)
        btnsearch = Button(self.menuframe, text="جستجوها", **MainApp.dic, font=self.mainfont,command=self.showGozaresh).pack(fill=X, padx=10,pady=10)
        self.show_welcome()


    def show_welcome(self):
        for item in self.contentframe.winfo_children():
            item.destroy()
        Label(self.contentframe,text="به آکادمی برنامه نویسی خوش آمدید",**MainApp.dic,font=self.mainfont).pack(pady=70)

    def showLang(self):
        z1=LanguageForm()
        z1.show_zabanform(self.contentframe)
        # z1.Load_table()

    def showostad(self):
        o1=OstadForm()
        o1.show_ostadform(self.contentframe)
        o1.load_table()

    def showstud(self):
        obj=StudForm()
        obj.show_studframe(self.contentframe)

    def showSabtenam(self):
        obj=SabtenamForm()
        obj.show_sabtenam(self.contentframe)

    def showGozaresh(self):
        obj=GozareshForm()
        obj.show_gozaresh(self.contentframe)