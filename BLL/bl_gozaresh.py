# لایه BLL فایل bl_gozaresh
from DAL.repository import Repository



class BL_Gozaresh:
    def search_lang(self,lang_name):
        repose=Repository()
        return repose.search_lang(lang_name)

    def blsearch_langOstad(self,nlang,nostad):
        repose=Repository()
        return repose.search_langOstad(nlang,nostad)

