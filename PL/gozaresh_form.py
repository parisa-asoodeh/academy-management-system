# لایه PL فایل gozaresh_form
from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from BE.mojodiatha import Language,Ostad,Student,student_language
from BLL.blLang import BLLanguage
# from BLL.blsabtenam import BlSabtenam
from BLL.bl_gozaresh import BL_Gozaresh


class GozareshForm:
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


    def show_gozaresh(self,contentframe):
        self.clear_contentframe(contentframe)
        Label(contentframe, text="< به فرم جستجو خوش آمدید >", **self.dic, font=self.mainfont).pack(pady=5)
        form_frame = Frame(contentframe, bg="#F5CB5C", width=750, height=500)
        form_frame.pack(pady=5)

        self.search_type=IntVar(form_frame)
        self.search_type.set(value=None)
        Radiobutton(form_frame,text="جستجو بر اساس زبان",font=self.mainfont,variable=self.search_type,value=0,bg="#F5CB5C",command=self.Enable_Function).place(relx=0.6,rely=0.07)
        Radiobutton(form_frame, text="جستجو بر اساس زبان و استاد", font=self.mainfont, variable=self.search_type, value=1,bg="#F5CB5C",command=self.Enable_Function).place(relx=0.15, rely=0.07)

        Label(form_frame,text="زبان",font=self.mainfont,bg="#F5CB5C",fg="#242423").place(relx=0.65, rely=0.2)
        objz=BLLanguage()
        self.combolang=ttk.Combobox(form_frame,font=self.mainfont,state="readonly",values=[item.name for item in objz.SelectALL(Language)])
        self.combolang.place(relx=0.4, rely=0.2)
        self.combolang.config(state=DISABLED)
        self.combolang.bind("<<ComboboxSelected>>",self.update_combo_ostad)

        Label(form_frame, text="نام استاد", font=self.mainfont, bg="#F5CB5C", fg="#242423").place(relx=0.65, rely=0.3)
        self.comboOstad = ttk.Combobox(form_frame, font=self.mainfont, state="readonly")
        self.comboOstad.place(relx=0.4, rely=0.3)
        self.comboOstad.config(state=DISABLED)

        self.btn_langostad=Button(form_frame, text="جستجو براساس زبان و استاد", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=15,state=DISABLED,command=self.onclick_search_LangOstad)
        self.btn_langostad.place(relx=0.15, rely=0.4)
        self.btnlang=Button(form_frame, text="جستجو براساس زبان ", font=self.mainfont, bg="#242423", fg="#F5CB5C", width=15,state=DISABLED,command=self.search_OnlyLang)
        self.btnlang.place(relx=0.5, rely=0.4)

        self.tblstud = ttk.Treeview(form_frame, columns=("Age", "Name", "Codemeli",), show="headings",height=14)
        self.tblstud.place(relx=0.15, rely=0.54)
        self.tblstud.column("Codemeli", width=200, anchor=CENTER)
        self.tblstud.heading("Codemeli", text="کد ملی")
        self.tblstud.column("Name", width=200, anchor=CENTER)
        self.tblstud.heading("Name", text="نام دانشجو")
        self.tblstud.column("Age", width=100, anchor=CENTER)
        self.tblstud.heading("Age", text="سن")

    def Enable_Function(self):
        if self.search_type.get()==0:
            self.comboOstad.set("")
            self.combolang.set("")
            self.combolang.config(state=NORMAL)
            self.btnlang.config(state=NORMAL)
            self.comboOstad.config(state=DISABLED)
            self.btn_langostad.config(state=DISABLED)
        elif self.search_type.get()==1:
            self.comboOstad.set("")
            self.combolang.set("")
            self.combolang.config(state=NORMAL)
            self.btnlang.config(state=DISABLED)
            self.comboOstad.config(state=NORMAL)
            self.btn_langostad.config(state=NORMAL)

    def update_combo_ostad(self,e):
        t=[]
        obj_zbl=BLLanguage()
        lst_zaban=obj_zbl.SelectALL(Language)
        zname=self.combolang.get()
        for item in lst_zaban:
            if item.name==zname:
                if item.ostads is None:
                    messagebox.showwarning("توجه","برای این زبان هنوز استادی ثبت نشده است")
                    return
                for ost in item.ostads:
                    t.append(ost.name)
        self.comboOstad["values"]=t
        self.comboOstad.set("")


    def search_OnlyLang(self):
        if self.combolang.get()=="":
            messagebox.showwarning("توجه","یک زبان انتخاب کنید")
            return

        lang_name=self.combolang.get()
        obj_blgozaresh=BL_Gozaresh()
        students=obj_blgozaresh.search_lang(lang_name)

        for item in self.tblstud.get_children():
            self.tblstud.delete(item)

        self.tblstud.tag_configure("even",background="#f0f0f0")
        self.tblstud.tag_configure("odd", background="#dcdcdc")

        if students:
            for index,student in enumerate(students):
                if index%2!=0:
                    self.tblstud.insert("","end",values=(student["age"],student["name"],student["codemeli"]),tags=("odd",))
                else:
                    self.tblstud.insert("", "end", values=(student["age"], student["name"], student["codemeli"]),tags=("even",))

        else:
            messagebox.showwarning("توجه","هیچ دانشجویی برای این زبان ثبت نام نکرده است")


    def onclick_search_LangOstad(self):

        if self.combolang.get()=="":
            messagebox.showwarning("توجه","لطفا یک زبان را انتخاب کنید")
            self.combolang.focus_set()
            return
        if self.comboOstad.get()=="":
            messagebox.showwarning("توجه","لطفا یک استاد را انتخاب کنید")
            self.comboOstad.focus_set()
            return

        name_lang=self.combolang.get()
        name_ostad=self.comboOstad.get()
        obj_blgozaresh=BL_Gozaresh()       #ولی هنوز متدشو ننوشتیم پس میریم تو لایه BLL
        answer=obj_blgozaresh.blsearch_langOstad(name_lang,name_ostad)
        for item in self.tblstud.get_children():
            self.tblstud.delete(item)
        self.tblstud.tag_configure("oddrow",background="#f0f0f0")
        self.tblstud.tag_configure("evenrow", background="#dcdcdc")
        if answer:
            for index,student in enumerate(answer):
                if index%2==0:
                    self.tblstud.insert("","end",values=(student["age"],student["name"],student["codemeli"]),tags=("evenrow",))
                else:
                    self.tblstud.insert("", "end", values=(student["age"], student["name"], student["codemeli"]),tags=("oddrow",))
        else:
            messagebox.showwarning("خطا","هیچ دانشجویی این زبان را با این استاد انتخاب نکرده است")