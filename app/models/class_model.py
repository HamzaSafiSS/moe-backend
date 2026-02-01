from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database.base import Base

class Class(Base):
    __tablename__ = "classes"

    id = Column(Integer, primary_key=True)
    grade_level = Column(Integer, nullable=False)
    section = Column(String, nullable=False)
    stream = Column(String)
    access_password_hash = Column(String)

    school_id = Column(Integer, ForeignKey("schools.id"))

    school = relationship("School", back_populates="classes")

    __table_args__ = (
        UniqueConstraint(
            "school_id",
            "grade_level",
            "section",
            name="unique_class_per_school"
        ),
    )
