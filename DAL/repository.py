# لایه DAL فایل repository
from sqlalchemy import create_engine,select,insert,delete,text,join,and_
from sqlalchemy.orm import sessionmaker
from BE.mojodiatha import student_language,Student,Language,Ostad

engine=create_engine("sqlite:///Akademi.db")

session1=sessionmaker(bind=engine)
session2=session1()

class Repository:
    def Create(self,obj):
        session2.add(obj)
        session2.commit()

    def Read_all(self,classname):
        return session2.query(classname).all()

    def ReadByid(self,classname,id):
        return session2.query(classname).filter(classname.id==id).first()

    def Update(self,classname,id,**kwargs):
        row=self.ReadByid(classname,id)
        if row is not None:
            for k,v in kwargs.items():
                setattr(row,k,v)
            session2.commit()
            return True
        else:
            return False

    def Delete(self,classname,id):
        row=self.ReadByid(classname,id)
        if row is not None:
            session2.delete(row)
            session2.commit()
            return True
        else:
            return False

    def check(self,classname,name):
        return session2.query(classname).filter(classname.name==name).first()

    def check_codemeli(self,classname,codemeli):
        return session2.query(classname).filter(classname.codemeli==codemeli).first()

    def ReadByNames(self,classname,name):
        return session2.query(classname).filter(classname.name==name).all()

    def Read_StudLang(self):
        x=select(student_language)
        result=session2.execute(x)
        return result.fetchall()

    def Add_sabtenam(self,sid,lid,oid):
        x=select(student_language).where(
            student_language.c.student_id==sid,
            student_language.c.language_id==lid
        )
        result=session2.execute(x).fetchone()
        if result:
            return False
        else:
            q=student_language.insert().values(
                student_id=sid,
                language_id=lid,
                ostad_id=oid
            )
            session2.execute(q)
            session2.commit()
            return True

    def Read_one_sabt(self,sid,lid,oid):
        q=select(student_language).where(
            student_language.c.student_id==sid,
            student_language.c.language_id == lid,
            student_language.c.ostad_id==oid
        )
        rows=session2.execute(q)
        row=rows.fetchone()
        return row

    def Delete_sabtenam(self,sid,lid,oid):
        q=delete(student_language).where(
            student_language.c.student_id == sid,
            student_language.c.language_id == lid,
            student_language.c.ostad_id == oid
        )
        ans=session2.execute(q)
        if ans.rowcount>0:
            session2.commit()
            return True
        else:
            return False

    # def search_Lang(self,langname):
    #     q=text("""
    #     SELECT daneshjo.id,daneshjo.name,daneshjo.codemeli,daneshjo.age
    #     FROM daneshjo
    #     JOIN student_language ON daneshjo.id=student_language.student_id
    #     JOIN zaban ON student_language.language_id=zaban.id
    #     WHERE zaban.name=:name_zaban
    #     """)
    #
    #     result=session2.execute(q,{"name_zaban":langname}).fetchall()
    #
    #     if result is None:
    #         return None
    #     else:
    #         return [{"id":row[0],"name":row[1],"codemeli":row[2],"age":row[3]}for row in result]

    def search_lang(self,langname):
        daneshjo_table=Student.__table__
        student_language_table=student_language
        zaban_table=Language.__table__

        j=(join(daneshjo_table,student_language_table,daneshjo_table.c.id==student_language_table.c.student_id).join(
            zaban_table,student_language_table.c.language_id==zaban_table.c.id)
        )

        x=select(
            daneshjo_table.c.id,daneshjo_table.c.name,daneshjo_table.c.codemeli,daneshjo_table.c.age
        ).select_from(j).where(zaban_table.c.name==langname)

        result=session2.execute(x).fetchall()

        if not result:
            return None
        return [{"id":row.id,"name":row.name,"codemeli":row.codemeli,"age":row.age}for row in result]


    # def search_langOstad(self,namelang,nameostad):
    #
    #     q=text("""
    #     SELECT daneshjo.id,daneshjo.name,daneshjo.codemeli,daneshjo.age
    #     FROM daneshjo
    #     JOIN student_language ON daneshjo.id=student_language.student_id
    #     JOIN zaban ON student_language.language_id=zaban.id
    #     JOIN ostad ON student_language.ostad_id=ostad.id
    #     WHERE zaban.name=:nlang AND ostad.name=:nostad
    #     """)
    #     result=session2.execute(q,{"nlang":namelang,"nostad":nameostad}).fetchall()
    #
    #     if not result:
    #         return None
    #     return [{"id":row[0],"name":row[1],"codemeli":row[2],"age":row[3]}for row in result]


    def search_langOstad(self, namelang, nameostad):
        daneshjo_table = Student.__table__
        student_language_table = student_language
        zaban_table = Language.__table__
        ostad_table = Ostad.__table__

        j = (join(daneshjo_table, student_language_table, daneshjo_table.c.id == student_language_table.c.student_id)
        .join(zaban_table, student_language_table.c.language_id == zaban_table.c.id)
        .join(ostad_table, student_language_table.c.ostad_id == ostad_table.c.id))

        x=(
            select(
                daneshjo_table.c.id,
                daneshjo_table.c.name,
                daneshjo_table.c.codemeli,
                daneshjo_table.c.age
            )
            .select_from(j).where(
                and_(
                    zaban_table.c.name==namelang,
                    ostad_table.c.name==nameostad
                )
            )
        )
        result=session2.execute(x).fetchall()

        if result:
            return [{"id":row.id,"name":row.name,"codemeli":row.codemeli,"age":row.age}for row in result]
        else:
            return None