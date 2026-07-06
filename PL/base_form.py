from tkinter import *


class BaseForm:
    def clear_contentframe(self, contentframe):
        for widget in contentframe.winfo_children():
            widget.destroy()