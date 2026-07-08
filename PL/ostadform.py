# لایه ostadform
from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from BLL.blLang import BLLanguage
from BE.mojodiatha import Language,Ostad
from BLL.blostad import BlOstad
from PL.base_form import BaseForm


class OstadForm(BaseForm):
    def __init__(self):
        self.dic={
            "bg": "#242423",
            "fg": "#F5CB5C",
            "width": 30,
            "height": 3
        }
        self.mainfont = font.Font(family="B Nazanin", size=16, weight="bold")


    def show_ostadform(self,contentframe):
        self.clear_contentframe(contentframe)

        Label(contentframe,text="< فرم ثبت اساتید >",**self.dic,font=self.mainfont).pack(pady=5)

        self.form_frame = Frame(contentframe, bg="#F5CB5C", width=900, height=600)
        self.form_frame.pack(pady=5)

        Label(self.form_frame, text="نام استاد", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.71, rely=0.04)
        self.tostadval = StringVar()
        self.toname = Entry(self.form_frame, font=self.mainfont, fg="#242423", bg="#CFDBD5", justify=RIGHT,textvariable=self.tostadval)
        self.toname.place(relx=0.52, rely=0.04)

        Label(self.form_frame, text="تخصص", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.71,rely=0.14)
        self.tespval = StringVar()
        self.tespname = Entry(self.form_frame, font=self.mainfont, fg="#242423", bg="#CFDBD5", justify=RIGHT,textvariable=self.tespval)
        self.tespname.place(relx=0.52, rely=0.14)

        Label(self.form_frame, text="زبان مورد نظر را انتخاب کنید", fg="#242423", bg="#F5CB5C", font=self.mainfont).place(relx=0.12,rely=0.044)
        b=BLLanguage()
        zaban=b.SelectALL(Language)
        self.combolanguage=ttk.Combobox(self.form_frame,values=[item.name for item in zaban],font=self.mainfont,state="readonly")
        self.combolanguage.place(relx=0.15,rely=0.12)

        Button(self.form_frame, text="ثبت", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_sabt).place(relx=0.11, rely=0.26)
        Button(self.form_frame, text="ویرایش", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_update).place(relx=0.37, rely=0.26)
        Button(self.form_frame, text="حذف", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_del).place(relx=0.63, rely=0.26)

        self.tableostad = ttk.Treeview(self.form_frame, columns=("zaban", "esp", "nameostad", "id"), show="headings", height=8)
        self.tableostad.place(relx=0.11, rely=0.4)
        self.tableostad.column("id", width=70, anchor=CENTER)
        self.tableostad.heading("id", text="کد")
        self.tableostad.column("nameostad", width=200, anchor=CENTER)
        self.tableostad.heading("nameostad", text="نام")
        self.tableostad.column("esp", width=200, anchor=CENTER)
        self.tableostad.heading("esp", text="تخصص")
        self.tableostad.column("zaban", width=170, anchor=CENTER)
        self.tableostad.heading("zaban", text="زبان")
        self.tableostad.bind("<ButtonRelease-1>", self.OnRowSelected)
        self.select_id=None

    def load_table(self):
        self.tableostad.tag_configure("oddrow",background="#f0f0f0")
        self.tableostad.tag_configure("evenrow", background="#dcdcdc")
        for item in self.tableostad.get_children():
            self.tableostad.delete(item)

        objblostad=BlOstad()
        rows_ostad=objblostad.SelectAll(Ostad)
        for index,ostd in enumerate(rows_ostad):
            obj_blzaban=BLLanguage()
            row_lang=obj_blzaban.SelectByid(Language,ostd.language_id)

            if index%2==0:
                self.tableostad.insert("","end",values=(row_lang.name,ostd.esp,ostd.name,ostd.id),tags=("evenrow",))
            else:
                self.tableostad.insert("", "end", values=(row_lang.name, ostd.esp, ostd.name, ostd.id),tags=("oddrow",))


    def onclick_sabt(self):
        if self.tostadval.get()=="":
            messagebox.showwarning("توجه","یک نام برای استاد انتخاب کنید")
            self.toname.focus_set()
            return

        lang_name=self.combolanguage.get()
        if lang_name:
            objbl_lang=BLLanguage()
            row_lang=objbl_lang.selectByname(Language,lang_name)

            obj_ostad=Ostad(name=self.tostadval.get(),esp=self.tespval.get(),language_id=row_lang.id)
            objbl_ostad=BlOstad()
            x=objbl_ostad.Add(obj_ostad)
            if x:
                messagebox.showinfo("نتیجه","با موفقیت ثبت شد")
                self.load_table()
                self.tostadval.set("")
                self.tespval.set("")
                self.combolanguage.set("")
            else:
                messagebox.showwarning("توجه","این استاد با این اسم قبلا ثبت شده است")



        else:
            messagebox.showwarning("توجه","یک زبان برای استاد وارد کنید")
            return


    def OnRowSelected(self,e):
        select_item=self.tableostad.selection()
        if select_item:
            value=self.tableostad.item(select_item,"values")
            self.select_id=value[3]
            self.tostadval.set(value[2])
            self.tespval.set(value[1])
            self.combolanguage.set(value[0])

    def onclick_update(self):
        if self.select_id is None:
            messagebox.showwarning("توجه","یک سطر از جدول را انتخاب کنید")
        else:
            objbl_ostad=BlOstad()
            name_lang=self.combolanguage.get()
            objbl_lang=BLLanguage()
            row_lang=objbl_lang.selectByname(Language,name_lang)
            x=objbl_ostad.Update(Ostad,self.select_id,name=self.tostadval.get(),esp=self.tespval.get(),language_id=row_lang.id)
            if x:
                messagebox.showinfo("نتیجه","با موفقیت ویرایش شد")
                self.load_table()
                self.tostadval.set("")
                self.tespval.set("")
                self.combolanguage.set("")
            else:
                messagebox.showwarning("توجه","رکورد مورد نظر جهت ویرایش یافت نشد")


    def onclick_del(self):
        if self.select_id is None:
            messagebox.showwarning("توجه","یک ردیف از جدول را انتخاب کنید")
            return
        objbl_ostad=BlOstad()
        x=objbl_ostad.Del(Ostad,self.select_id)
        if x == 1:
            messagebox.showinfo("نتیجه", "با موفقیت حذف شد")
            self.load_table()
            self.tespval.set("")
            self.tostadval.set("")
            self.combolanguage.set("")

        elif x == 2:
            messagebox.showwarning(
                "توجه",
                "این استاد قابل حذف نیست زیرا دانشجو برای دوره‌های او ثبت‌نام کرده است."
            )

        else:
            messagebox.showwarning(
                "توجه",
                "رکورد یافت نشد."
            )
        