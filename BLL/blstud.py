# فایل blstud
from BE.mojodiatha import Student
from DAL.repository import Repository

class BlStud:
    def add_stud(self,obj):
        if len(obj.codemeli)!=10:
            return 0

        if not(len(obj.phone)==11 and obj.phone[0]=="0"):
            return 1
        # if len(obj.phone)!=11 or obj.phone[0]!="0":
        #     return 1

        if int(obj.age)<9:
            return 2
        repose=Repository()
        x=repose.check_codemeli(Student,obj.codemeli)
        if not x:
            repose.Create(obj)
            return 3
        else:
            return 4

    def select_all(self,classname):
        repose=Repository()
        return repose.Read_all(classname)

    def SelectByName(self,classname,name):
        repose=Repository()
        return repose.ReadByNames(classname,name)

    def Update(self,classname,id,**kwargs):
        if len(kwargs["codemeli"])!=10:
            return 0
        if len(kwargs["phone"])!=11:
            return 1
        if int(kwargs["age"])<9:
            return 2
        repose=Repository()
        x=repose.Update(classname,id,**kwargs)
        if x:
            return 3
        else:
            return 4

    def Del(self, classname, id):
        repose = Repository()
        student = repose.ReadByid(classname, id)
        if student is None:
            return 0
        if student.languages:
            return 2
        repose.Delete(classname, id)
        return 1

    def SelectById(self,classname,id):
        repose = Repository()
        return repose.ReadByid(classname,id)

    def SelectByCodemeli(self,classname,codemeli):
        repose = Repository()
        return repose.check_codemeli(classname,codemeli)



