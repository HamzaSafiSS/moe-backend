from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.base import Base

class Region(Base):
    __tablename__ = "regions"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

    zones = relationship("Zone", back_populates="region")


class Zone(Base):
    __tablename__ = "zones"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    region_id = Column(Integer, ForeignKey("regions.id"))

    region = relationship("Region", back_populates="zones")
    woredas = relationship("Woreda", back_populates="zone")


class Woreda(Base):
    __tablename__ = "woredas"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    zone_id = Column(Integer, ForeignKey("zones.id"))

    zone = relationship("Zone", back_populates="woredas")
    schools = relationship("School", back_populates="woreda")
