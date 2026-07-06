# لایه sabtenamform
from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from BLL.blLang import BLLanguage
from BLL.blstud import BlStud
from BLL.blostad import BlOstad
from BE.mojodiatha import Language,Ostad,Student,student_language
from BLL.blsabtenam import BlSabtenam

class SabtenamForm:
    def __init__(self):
        self.dic = {
            "bg": "#242423",
            "fg": "#F5CB5C",
            "width": 30,
            "height": 3
        }
        self.mainfont = font.Font(family="B Nazanin", size=16, weight="bold")

    def clear_contentframe(self, contentframe):
        for item in contentframe.winfo_children():
            item.destroy()

    def show_sabtenam(self,contentframe):
        self.clear_contentframe(contentframe)
        Label(contentframe, text="به فرم ثبت نام خوش آمدید", **self.dic, font=self.mainfont).pack(pady=5)
        form_frame = Frame(contentframe, bg="#F5CB5C", width=750, height=500)
        form_frame.pack(pady=5)

        Label(form_frame, text="نام دانشجو", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.57,rely=0.02)
        objbl_stud=BlStud()
        students=objbl_stud.select_all(Student)
        self.combosname=ttk.Combobox(form_frame,font=self.mainfont,state="readonly",values=list(set(item.name for item in students)))
        self.combosname.place(relx=0.27,rely=0.02)

        self.combosname.bind("<<ComboboxSelected>>",self.update_ComboCodemeli)
        Label(form_frame, text="شماره ملی", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.57,rely=0.11)
        self.combocodemeli = ttk.Combobox(form_frame, font=self.mainfont, state="readonly")
        self.combocodemeli.place(relx=0.27, rely=0.11)

        Label(form_frame, text="انتخاب دوره", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.57,rely=0.21)
        objbl_lang=BLLanguage()
        row_langs=objbl_lang.SelectALL(Language)
        self.combolang=ttk.Combobox(form_frame,font=self.mainfont,state="readonly",values=[item.name for item in row_langs])
        self.combolang.place(relx=0.27,rely=0.21)

        Label(form_frame, text="انتخاب استاد", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.57,rely=0.30)
        self.combolang.bind("<<ComboboxSelected>>",self.update_OstadCombo)
        self.comboOstad = ttk.Combobox(form_frame, font=self.mainfont, state="readonly")
        self.comboOstad.place(relx=0.27, rely=0.30)

        Button(form_frame, text="ثبت نام", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_sabt).place(relx=0.15, rely=0.4)
        Button(form_frame, text="حذف", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_del).place(relx=0.5, rely=0.4)

        self.tblsabtenam = ttk.Treeview(form_frame, columns=("tchr", "zbn", "age", "sname", "meli"), show="headings",height=14)
        self.tblsabtenam.place(relx=0.05, rely=0.53)
        self.tblsabtenam.column("meli", width=200, anchor=CENTER)
        self.tblsabtenam.heading("meli", text="شماره ملی")
        self.tblsabtenam.column("sname", width=150, anchor=CENTER)
        self.tblsabtenam.heading("sname", text="نام دانشجو")
        self.tblsabtenam.column("age", width=80, anchor=CENTER)
        self.tblsabtenam.heading("age", text="سن")
        self.tblsabtenam.column("zbn", width=100, anchor=CENTER)
        self.tblsabtenam.heading("zbn", text="زبان")
        self.tblsabtenam.column("tchr", width=150, anchor=CENTER)
        self.tblsabtenam.heading("tchr", text="نام استاد")
        self.Load_table()
        self.tblsabtenam.bind("<ButtonRelease-1>",self.onclick_row)


    def update_ComboCodemeli(self,e):
        self.combocodemeli.set("")
        name=self.combosname.get()

        objbl_stud=BlStud()
        row_students=objbl_stud.SelectByName(Student,name)
        lst_codemeli=[]
        for item in row_students:
            lst_codemeli.append(item.codemeli)
            self.combocodemeli["values"]=lst_codemeli


    def update_OstadCombo(self,event):
        self.comboOstad.set("")
        name=self.combolang.get()
        objbl_lang=BLLanguage()
        row_lang=objbl_lang.selectByname(Language,name)
        lst_ostad=[item.name for item in row_lang.ostads]
        self.comboOstad["values"]=lst_ostad


    def Load_table(self):
        self.tblsabtenam.tag_configure("oddrow", background="#f0f0f0")
        self.tblsabtenam.tag_configure("evenrow", background="#dcdcdc")
        for item in self.tblsabtenam.get_children():
            self.tblsabtenam.delete(item)
        blsabt=BlSabtenam()
        result=blsabt.select_all()

        blostad=BlOstad()
        blstud=BlStud()
        bllang=BLLanguage()

        for index,item in enumerate(result):

            objstud=blstud.SelectById(Student,item[0])
            objostad=blostad.SelactById(Ostad,item[2])
            objlang=bllang.SelectByid(Language,item[1])

            if index%2==0:
                self.tblsabtenam.insert("","end",values=(objostad.name,objlang.name,objstud.age,objstud.name,objstud.codemeli),tags=('evenrow',))
            else:
                self.tblsabtenam.insert("", "end", values=(objostad.name, objlang.name, objstud.age, objstud.name, objstud.codemeli), tags=('oddrow',))

    def onclick_sabt(self):
        if self.combocodemeli.get()=="" or self.comboOstad.get()=="" or self.combosname.get()=="" or self.combolang.get()=="":
            messagebox.showwarning("توجه","همه گزینه هارو پر کنید")
            return

        blstud=BlStud()
        objstud=blstud.SelectByCodemeli(Student,self.combocodemeli.get())
        if objstud is None:
            messagebox.showwarning("توجه","دانشجویی با این اسم ذخیره نشده است")
            return

        bllang=BLLanguage()
        obj_lang=bllang.selectByname(Language,self.combolang.get())
        if obj_lang is None:
            messagebox.showwarning("توجه", "این زبان  ذخیره نشده است")
            return

        objBlostad=BlOstad()
        objostad=objBlostad.CheckByName_bl(Ostad,self.comboOstad.get())
        if objostad is None:
            messagebox.showwarning("توجه", "استادی با این نام پیدا نشد!")
            return

        blsabtnam=BlSabtenam()
        answer=blsabtnam.Add_blsabt(objstud.id,obj_lang.id,objostad.id)
        if not answer:
            messagebox.showwarning("توجه","این دانشجو قبلا در این دوره ثبت نام کرده است")
        else:
            messagebox.showinfo("نتیجه", "با موفقیت ثبت شد")
            self.Load_table()
            self.combosname.set("")
            self.combocodemeli.set("")
            self.comboOstad.set("")
            self.combolang.set("")

    def onclick_row(self,event):
        select_item=self.tblsabtenam.selection()
        if select_item:
            values=self.tblsabtenam.item(select_item,"values")
            self.comboOstad.set(values[0])
            self.combolang.set(values[1])
            self.combosname.set(values[3])
            self.combocodemeli.set(values[4])

    def onclick_del(self):
        if self.combocodemeli.get()=="" or self.combosname.get()=="" or self.combolang.get()=="" or self.comboOstad.get()=="":
            messagebox.showwarning("توجه","لطفا همه موارد را وارد کنید")
            return
        objbl_stud=BlStud()
        objbl_lang=BLLanguage()
        objbl_ostad=BlOstad()
        objbl_sabtenam=BlSabtenam()

        objstud=objbl_stud.SelectByCodemeli(Student,self.combocodemeli.get())
        objlang=objbl_lang.selectByname(Language,self.combolang.get())
        objostad=objbl_ostad.CheckByName_bl(Ostad,self.comboOstad.get())

        row=objbl_sabtenam.select_one(objstud.id,objlang.id,objostad.id)
        # print(row)
        if row:
            x=objbl_sabtenam.del_bl_sabtenam(objstud.id,objlang.id,objostad.id)
            if x:
                messagebox.showinfo("نتیجه","با موفقیت حذف شد")
                self.Load_table()
                self.combosname.set("")
                self.combocodemeli.set("")
                self.comboOstad.set("")
                self.combolang.set("")
        else:
            messagebox.showwarning("اخطار","دانشجویی با این نام ثبت نام نکرده است")