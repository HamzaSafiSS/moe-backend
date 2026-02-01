from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from app.database.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)

    role = Column(
        Enum(
            "admin",
            "regional",
            "zone",
            "woreda",
            "school_admin",
            name="user_roles"
        ),
        nullable=False
    )

    region_id = Column(Integer, ForeignKey("regions.id"), nullable=True)
    zone_id = Column(Integer, ForeignKey("zones.id"), nullable=True)
    woreda_id = Column(Integer, ForeignKey("woredas.id"), nullable=True)
