from sqlalchemy import Column, Integer, String, Float, DateTime, func
from database import Base


class Plant (Base):

    __tablename__ = "plants"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    water_frequency_days = Column(Integer, nullable=False)
    sunlight = Column(String(20), nullable=False)

class Profile (Base):

    __tablename__ = "profiles"

    id = Column(String(36), primary_key=True)
    latitude = Column(Float())
    longitude = Column(Float())
    location_label = Column(String(100))
    created_at = Column(DateTime(), server_default=func.now(), nullable=False)