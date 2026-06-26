import datetime
from typing import List
from typing import Optional
from sqlalchemy import ForeignKey, func, create_engine, SMALLINT, insert, delete, update, select, BIGINT
from sqlalchemy import String , DECIMAL , DateTime , TIME , Boolean , INTEGER , NUMERIC
from sqlalchemy.orm import DeclarativeBase, Session, relationship
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.sql.functions import count

engine = create_engine('postgresql+psycopg2://postgres:1@db:5432/postgres')


class Base(DeclarativeBase): # models -> table holatiga o'tkizadi
    pass

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    chat_id: Mapped[int] = mapped_column(BIGINT , nullable=True) # varchar
    fullname: Mapped[Optional[str]]
    created_at: Mapped[str] =  mapped_column(DateTime , server_default=func.now())

    def __repr__(self) -> str:
        return f"User(id={self.id}, name={self.name}, fullname={self.fullname})"

class Category(Base):
    __tablename__ = "categories"
    id : Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[str]
    products : Mapped[list['Product']] = relationship(back_populates="category")

class Product(Base):
    __tablename__ = "products"
    id : Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[int]  =mapped_column(INTEGER)
    category_id : Mapped[int] = mapped_column(ForeignKey('categories.id' , ondelete="cascade"))
    category : Mapped['Category'] = relationship(back_populates="products")


class Student(Base):
    __tablename__ = "students"
    id : Mapped[int] = mapped_column(primary_key=True)
    fullname : Mapped[str]
    subjects : Mapped[list['Subject']] = relationship(secondary="students_subjects" , back_populates="students")

class StudentSubject(Base):
    __tablename__ = "students_subjects"
    id: Mapped[int] = mapped_column(primary_key=True)
    student_id : Mapped[int] = mapped_column(ForeignKey('students.id' , ondelete='cascade'))
    subject_id : Mapped[int] = mapped_column(ForeignKey('subjects.id' , ondelete='cascade'))


class Subject(Base):
    __tablename__ = "subjects"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    students : Mapped[list['Student']] = relationship(secondary="students_subjects" , back_populates="subjects")

    def __repr__(self):
        return f"{self.title}"


metadata = Base.metadata

#
session = Session(engine)


# qry = insert(Category).values(title = 'New category')
# qry = delete(Category).filter(Category.id == 1)
# qry = update(Category).filter(Category.id == 2).values(title="New 2")
# qry = select(Category , count(Product.id)).join(Product).order_by(Category.id).group_by(Category)
# qry = select(Student).join(StudentSubject).join(Subject)
# print(qry)
# print(qry)

# print(list(session.execute(qry).scalars()))
# for category , count in session.execute(qry).fetchall():
#     print(category.products , count) # n + 1
#
# for student in session.execute(qry).scalars():
#     print(student.fullname , student.subjects)


# DML -> select , insert , update , delete
# relationship ->
# wen admin





