from sqlalchemy import Column, Integer, String
from database import Base


class Plant (Base):

    __tablename__ = "plants"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    water_frequency_days = Column(Integer, nullable=False)
    sunlight = Column(String(20), nullable=False)

