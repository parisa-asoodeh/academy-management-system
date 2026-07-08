# لایه BE فایل mojodiatha
from sqlalchemy import Column,String,Integer,ForeignKey,Table
from sqlalchemy.orm import declarative_base,relationship
from database import engine
Base=declarative_base()


student_language=Table(
    "student_language",
    Base.metadata,
    Column("student_id",Integer,ForeignKey("daneshjo.id"),primary_key=True),
    Column("language_id",Integer,ForeignKey("zaban.id"),primary_key=True),
    Column("ostad_id",Integer,ForeignKey("ostad.id"),nullable=False)
)

class Language(Base):
    __tablename__="zaban"
    id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    term=Column(Integer,nullable=False)
    def __init__(self,name,term):
        self.name=name
        self.term=term
    students=relationship("Student",secondary=student_language,back_populates="languages")
    ostads = relationship("Ostad", back_populates="language")


class Student(Base):
    __tablename__="daneshjo"
    id=Column(Integer,primary_key=True)
    codemeli=Column(String,nullable=False,unique=True)
    name=Column(String,nullable=False)
    age=Column(Integer,nullable=False)
    phone=Column(String)

    languages=relationship("Language",secondary=student_language,back_populates="students")

    def __init__(self,codemeli,name,age,phone):
        self.codemeli=codemeli
        self.name=name
        self.age=age
        self.phone=phone


class Ostad(Base):
    __tablename__="ostad"
    id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    esp=Column(String)
    language_id=Column(Integer,ForeignKey("zaban.id"))

    language=relationship("Language",back_populates="ostads")
    students = relationship("Student",secondary=student_language,viewonly=True)



Base.metadata.create_all(engine)