# فایل blLang
from BE.mojodiatha import Language
from DAL.repository import Repository

class BLLanguage:
    def Add(self,obj):
        repose=Repository()
        if not repose.check(Language,obj.name):
            repose.Create(obj)
            return True
        else:
            return False

    def SelectALL(self,classname):
        repose=Repository()
        return repose.Read_all(classname)

    def Update(self,classname,id,**kwargs):
        repose = Repository()
        return repose.Update(classname,id,**kwargs)

    def Del(self,classname,id):
        repose = Repository()
        x=repose.Delete(classname,id)
        return x

    def SelectByid(self,classname,id):
        repose = Repository()
        return repose.ReadByid(classname,id)

    def selectByname(self,classname,name):
        repose = Repository()
        return repose.check(classname,name)
