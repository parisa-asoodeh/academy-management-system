# فایل blsabtenam
from DAL.repository import Repository



class BlSabtenam:
    def select_all(self):
        repose=Repository()
        return repose.Read_StudLang()

    def Add_blsabt(self,studid,langid,ostadid):
        repose=Repository()
        return repose.Add_sabtenam(studid,langid,ostadid)

    def select_one(self,studid,langid,ostadid):
        repose=Repository()
        return repose.Read_one_sabt(studid,langid,ostadid)

    def del_bl_sabtenam(self,stud_id,lang_id,ostad_id):
        repose = Repository()
        return repose.Delete_sabtenam(stud_id,lang_id,ostad_id)
