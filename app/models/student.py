from sqlalchemy import Column, Integer, String, Date, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.database.base import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    student_id_str = Column(String, unique=True, nullable=False)

    first_name = Column(String)
    last_name = Column(String)
    dob = Column(Date)
    gender = Column(String)

    parent_contact = Column(JSON)

    school_id = Column(Integer, ForeignKey("schools.id"))
    class_id = Column(Integer, ForeignKey("classes.id"))
