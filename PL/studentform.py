# لایه studentform
from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from BLL.blLang import BLLanguage
from BLL.blstud import BlStud
from BE.mojodiatha import Language,Ostad,Student
from PL.base_form import BaseForm

class StudForm(BaseForm):
    def __init__(self):
        self.dic = {
            "bg": "#242423",
            "fg": "#F5CB5C",
            "width": 30,
            "height": 3
        }
        self.select_id=None
        self.mainfont = font.Font(family="B Nazanin", size=16, weight="bold")


    def show_studframe(self,contentframe):
        self.clear_contentframe(contentframe)
        Label(contentframe, text="< فرم ثبت دانشجو >", **self.dic, font=self.mainfont).pack(pady=0.01)

        self.form_frame = Frame(contentframe, bg="#F5CB5C", width=900, height=600)
        self.form_frame.pack(pady=1)



        Label(self.form_frame, text="شماره ملی", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.35,rely=0.02)
        self.scodemeli_val = StringVar()
        self.tscodemeli = Entry(self.form_frame, font=self.mainfont, fg="#242423", bg="#CFDBD5", justify=RIGHT,textvariable=self.scodemeli_val)
        self.tscodemeli.place(relx=0.15, rely=0.02)

        Label(self.form_frame, text="نام دانشجو", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.75,rely=0.02)
        self.snameval = StringVar()
        self.tsname = Entry(self.form_frame, font=self.mainfont, fg="#242423", bg="#CFDBD5", justify=RIGHT,textvariable=self.snameval)
        self.tsname.place(relx=0.55, rely=0.02)

        Label(self.form_frame, text="سن دانشجو", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.75,rely=0.12)
        self.sageval = StringVar()
        self.tsage = Entry(self.form_frame, font=self.mainfont, fg="#242423", bg="#CFDBD5", justify=RIGHT,textvariable=self.sageval)
        self.tsage.place(relx=0.55, rely=0.12)

        Label(self.form_frame, text="شماره تماس", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.35,rely=0.12)
        self.sphoneval = StringVar()
        self.tphone = Entry(self.form_frame, font=self.mainfont, fg="#242423", bg="#CFDBD5", justify=RIGHT,textvariable=self.sphoneval)
        self.tphone.place(relx=0.15, rely=0.12)

        Button(self.form_frame, text="ثبت", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_sabt).place(relx=0.11, rely=0.25)
        Button(self.form_frame, text="ویرایش", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_update).place(relx=0.37, rely=0.25)
        Button(self.form_frame, text="حذف", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_DeleteStud).place(relx=0.63, rely=0.25)

        self.tblstud = ttk.Treeview(self.form_frame, columns=("phone", "age", "sname", "meli","code"), show="headings",height=8)
        self.tblstud.place(relx=0.11, rely=0.4)
        self.tblstud.column("phone", width=200, anchor=CENTER)
        self.tblstud.heading("phone", text="تلفن")
        self.tblstud.column("age", width=80, anchor=CENTER)
        self.tblstud.heading("age", text="سن")
        self.tblstud.column("sname", width=150, anchor=CENTER)
        self.tblstud.heading("sname", text="نام")
        self.tblstud.column("meli", width=170, anchor=CENTER)
        self.tblstud.heading("meli", text="شماره ملی")
        self.tblstud.column("code", width=70, anchor=CENTER)
        self.tblstud.heading("code", text="کد")
        self.load_table()
        self.tblstud.bind("<ButtonRelease-1>", self.OnRowSelected)
        self.select_id=None

    def load_table(self):
        self.tblstud.tag_configure("oddrow", background="#f0f0f0")
        self.tblstud.tag_configure("evenrow", background="#dcdcdc")
        for item in self.tblstud.get_children():
            self.tblstud.delete(item)
        objbl_stud=BlStud()
        rows=objbl_stud.select_all(Student)
        for index,stud in enumerate(rows):
            if index%2==0:
                self.tblstud.insert("", "end", values=(stud.phone, stud.age, stud.name, stud.codemeli,stud.id),tags=("evenrow",))
            else:
                self.tblstud.insert("", "end", values=(stud.phone, stud.age, stud.name, stud.codemeli, stud.id),tags=("oddrow",))




    def onclick_sabt(self):
        if not self.scodemeli_val.get().isdigit():
            messagebox.showwarning("توجه","برای کدملی باید عدد وارد کنید")
            self.tscodemeli.focus_set()
            return
        if not self.snameval.get():
            messagebox.showwarning("توجه", "اسم را وارد کنید")
            self.tsname.focus_set()
            return
        if not self.sageval.get().isdigit():
            messagebox.showwarning("توجه", "برای سن باید عدد وارد کنید")
            self.tsage.focus_set()
            return
        phone=self.sphoneval.get()
        if not phone.isdigit():
            messagebox.showwarning("توجه", "شماره تلفن فقط باید شامل عدد باشد")
            self.tphone.focus_set()
            return
        objbl_stud=BlStud()
        obj_stud=Student(self.scodemeli_val.get(),self.snameval.get(),self.sageval.get(),self.sphoneval.get())
        x=objbl_stud.add_stud(obj_stud)
        if x==0:
            messagebox.showwarning("توجه","کد ملی باید ده رقمی باشد و فقط شامل اعداد باشد")
            self.tscodemeli.focus_set()
        elif x==1:
            messagebox.showwarning("توجه", "شماره تماس باید یازده رقمی باشد و با صفر شروع شود")
            self.tphone.focus_set()
        elif x==2:
            messagebox.showwarning("توجه", "سن غیر مجاز است")
            self.tsage.focus_set()
        elif x==3:
            messagebox.showinfo("صحیح", "با موفقیت ثبت شد")
            self.load_table()
            self.scodemeli_val.set("")
            self.snameval.set("")
            self.sageval.set("")
            self.sphoneval.set("")
            self.tscodemeli.focus_set()
        else:
            messagebox.showwarning("توجه","دانشجو با این کد ملی قبلا ذخیره شده است")

    def OnRowSelected(self,e):
        selected_item=self.tblstud.selection()
        if selected_item:
            values=self.tblstud.item(selected_item,"values")
            self.select_id=values[4]
            self.scodemeli_val.set(values[3])
            self.snameval.set(values[2])
            self.sageval.set(values[1])
            self.sphoneval.set(values[0])
            

    def onclick_DeleteStud(self):
        if self.select_id is None:
            messagebox.showwarning("توجه","برای حذف ابتدا یک سطر را انتخاب کنید")
            return
        objbl_stud = BlStud()
        x=objbl_stud.Del(Student,self.select_id)
        if x == 1:
            messagebox.showinfo("صحیح", "رکورد موردنظر حذف شد")
            self.load_table()
            self.scodemeli_val.set("")
            self.snameval.set("")
            self.sageval.set("")
            self.sphoneval.set("")
            self.tscodemeli.focus_set()
        elif x == 2:
            messagebox.showwarning(
                "توجه",
                "این دانشجو قابل حذف نیست زیرا در یک یا چند دوره ثبت‌نام کرده است."
            )
        else:
            messagebox.showwarning(
                "توجه",
                "رکورد مورد نظر جهت حذف یافت نشد."
            )


    def onclick_update(self):
        if self.select_id is None:
            messagebox.showwarning("توجه","هیچ سطری انتخاب نشده")
            return
        if not self.scodemeli_val.get().isdigit():
            messagebox.showwarning("توجه","برای کدملی باید عدد وارد کنید")
            self.tscodemeli.focus_set()
            return
        if not self.snameval.get():
            messagebox.showwarning("توجه","اسم را وارد کنید")
            self.tsname.focus_set()
            return
        if not self.sageval.get().isdigit():
            messagebox.showwarning("توجه","برای سن باید عدد وارد کنید")
            self.tsage.focus_set()
            return
        phone=self.sphoneval.get()
        if not phone.isdigit():
            messagebox.showwarning("توجه","شماره تلفن فقط باید شامل عدد باشد")
            self.tphone.focus_set()
            return
        objbl_stud=BlStud()
        x=objbl_stud.Update(Student,self.select_id,codemeli=self.scodemeli_val.get(),name=self.snameval.get(),age=self.sageval.get(),phone=self.sphoneval.get())
        if x==0:
            messagebox.showwarning("توجه","کد ملی باید ده رقمی باشد")
            self.tscodemeli.focus_set()
        elif x==1:
            messagebox.showwarning("توجه", "شماره تماس باید یازده رقمی باشد و با صفر شروع شود")
            self.tphone.focus_set()
        elif x==2:
            messagebox.showwarning("توجه", "سن دانشجو غیر مجاز است")
            self.tsage.focus_set()
        elif x==3:
            messagebox.showinfo("صحیح", "با موفقیت ویرایش شد")
            self.load_table()
            self.scodemeli_val.set("")
            self.snameval.set("")
            self.sageval.set("")
            self.sphoneval.set("")
            self.tscodemeli.focus_set()
        else:
            messagebox.showwarning("توجه","رکورد مورد نظر جهت ویرایش یافت نشد")