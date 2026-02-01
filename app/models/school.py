from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from sqlalchemy.orm import relationship
from app.database.base import Base

class School(Base):
    __tablename__ = "schools"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    type = Column(String)
    status = Column(
        Enum("Pending", "Active", name="school_status"),
        default="Pending"
    )

    woreda_id = Column(Integer, ForeignKey("woredas.id"))

    woreda = relationship("Woreda", back_populates="schools")
    classes = relationship("Class", back_populates="school")
