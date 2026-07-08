# لایه langForm
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import font
from BE.mojodiatha import Language
from BLL.blLang import BLLanguage
from PL.base_form import BaseForm


class LanguageForm(BaseForm):
    def __init__(self):
        self.dic={
            "bg": "#242423",
            "fg": "#F5CB5C",
            "width": 30,
            "height": 3
        }
        self.mainfont = font.Font(family="B Nazanin", size=16, weight="bold")
        self.select_id=None
        # self.tblzaban=None


    def show_zabanform(self,contentframe):
        self.clear_contentframe(contentframe)

        Label(contentframe, text="< ثبت زبان جدید >", **self.dic, font=self.mainfont).pack(pady=20)

        self.form_frame=Frame(contentframe,bg="#F5CB5C",width=750,height=550)
        self.form_frame.pack(pady=5)

        Label(self.form_frame,text="نام زبان برنامه نویسی",fg="#242423",bg="#F5CB5C",font=self.mainfont).place(relx=0.63,rely=0.08)

        self.tzval=StringVar()
        self.tzname=Entry(self.form_frame,font=self.mainfont,fg="#242423",bg="#CFDBD5",justify=RIGHT,textvariable=self.tzval)
        self.tzname.place(relx=0.4,rely=0.08)

        self.rval=IntVar()
        rwin=Radiobutton(self.form_frame,font=self.mainfont,value=1,text="تحت ویندوز",bg="#F5CB5C",variable=self.rval).place(relx=0.2,rely=0.03)
        rweb=Radiobutton(self.form_frame,font=self.mainfont,value=2,text="تحت وب",bg="#F5CB5C",variable=self.rval).place(relx=0.2,rely=0.11)

        Button(self.form_frame,text="ثبت زبان",font=self.mainfont,bg="#242423",fg="#F5CB5C",width=13,command=self.onclick).place(relx=0.05,rely=0.23)
        Button(self.form_frame, text="ویرایش زبان", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_update).place(relx=0.37, rely=0.23)
        Button(self.form_frame, text="حذف زبان", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=13,command=self.onclick_delete).place(relx=0.68, rely=0.23)

        self.tblzaban=ttk.Treeview(self.form_frame,columns=("term","name","id"),show="headings",height=7)
        self.tblzaban.place(relx=0.17,rely=0.4)
        self.tblzaban.column("id",width=80,anchor=CENTER)
        self.tblzaban.heading("id",text="کد")
        self.tblzaban.column("name", width=200, anchor=CENTER)
        self.tblzaban.heading("name", text="نام")
        self.tblzaban.column("term", width=200, anchor=CENTER)
        self.tblzaban.heading("term", text="ترم")
        self.tblzaban.bind("<ButtonRelease-1>", self.OnRowSelected)
        self.Load_table()
        # self.select_id=None


    def Load_table(self):
        self.tblzaban.tag_configure("oddrow",background="#f0f0f0")
        self.tblzaban.tag_configure("evenrow", background="#dcdcdc")
        for item in self.tblzaban.get_children():
            self.tblzaban.delete(item)

        obblang=BLLanguage()
        rows=obblang.SelectALL(Language)
        for index,v in enumerate(rows):
            if index%2==0:
                self.tblzaban.insert("","end",values=(v.term,v.name,v.id),tags=("evenrow",))
            else:
                self.tblzaban.insert("", "end", values=(v.term, v.name, v.id), tags=("oddrow",))

    def onclick(self):
        if self.tzval.get()=="":
            messagebox.showwarning("توجه","لطفا اسم زبان را وارد کنید")
            self.tzname.focus_set()
            return
        if self.rval.get()!=1 and self.rval.get()!=2:
            messagebox.showwarning("توجه","حتما یکی از گزینه های ترم را انتخاب کنید")
            return
        objz=Language(self.tzval.get(),self.rval.get())
        blz=BLLanguage()
        result=blz.Add(objz)
        if result:
            messagebox.showinfo("نتیجه","با موفقیت ثبت شد")
            self.Load_table()
            self.tzval.set("")
            self.rval.set(value=1)
        else:
            messagebox.showerror("خطا","این زبان قبلا ذخیره شده است")

    def OnRowSelected(self,e):
        select_item=self.tblzaban.selection()
        if select_item:
            valuezaban=self.tblzaban.item(select_item,"values")
            print(valuezaban)
            self.select_id=valuezaban[2]
            self.tzval.set(valuezaban[1])
            self.rval.set(value=valuezaban[0])

    def onclick_delete(self):
        if self.select_id is None:
            messagebox.showwarning("توجه","یک سطر را جهت حذف انتخاب کنید")
            return
        objbl=BLLanguage()
        result = objbl.Del(Language, self.select_id)

        if result == 1:
            messagebox.showinfo("نتیجه", "با موفقیت حذف شد")
            self.tzval.set("")
            self.rval.set(value=1)
            self.Load_table()
        elif result == 2:
            messagebox.showwarning(
                "توجه",
                "این زبان قابل حذف نیست زیرا یک یا چند استاد به آن اختصاص داده شده‌اند."
            )
        else:
            messagebox.showerror(
                "خطا",
                "رکورد مورد نظر یافت نشد."
            )


    def onclick_update(self):
        if self.select_id is None:
            messagebox.showwarning("توجه","لطفا یک سطر را انتخاب کنید")
            return
        objbl=BLLanguage()
        answer=objbl.Update(Language,self.select_id,name=self.tzval.get(),term=self.rval.get())
        if answer:
            messagebox.showinfo("نتیجه","با موفقیت ثبت شد")
            self.Load_table()
            self.tzval.set("")
            self.tzname.focus_set()
            self.rval.set(value=1)

        else:
            messagebox.showwarning("توجه","رکورد جهت ویرایش یافت نشد")
