from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, String, Integer, ForeignKey, Table

Base = declarative_base()

Enrollment = Table(
    "student_course",
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True)
)

class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True)
    full_name = Column(String(50))
    email = Column(String(15))
    
    course = relationship("Course",secondary= Enrollment, back_populates="student")
    
class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    
    student = relationship("Student",secondary= Enrollment, back_populates="course")