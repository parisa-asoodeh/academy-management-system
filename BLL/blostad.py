# فایل blostad
from BE.mojodiatha import Ostad
from DAL.repository import Repository

class BlOstad:
    def Add(self,obj):
        repose=Repository()
        if not repose.check(Ostad,obj.name):
            repose.Create(obj)
            return True
        else:
            return False

    def SelectAll(self,classname):
        repose=Repository()
        return repose.Read_all(classname)

    def Update(self,classname,id,**kwargs):
        repose = Repository()
        return repose.Update(classname,id,**kwargs)

    def Del(self, classname, id):
        repose = Repository()
        ostad = repose.ReadByid(classname, id)
        if ostad is None:
            return 0
        if ostad.students:
            return 2
        repose.Delete(classname, id)
        return 1

    def SelactById(self,classname,id):
        repose = Repository()
        return repose.ReadByid(classname,id)

    def CheckByName_bl(self,classname,name):
        repose = Repository()
        return repose.check(classname,name)
