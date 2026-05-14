from db import Base
from sqlalchemy import Column, Integer, String, TIMESTAMP, Boolean, text



class SensorData(Base):
    __tablename__ = "sensordata"
    id = Column(Integer,primary_key=True,nullable=False)
    humidity = Column(Integer,nullable=False)
    temp = Column(Integer,nullable=False)
    gas = Column(Integer,nullable=False)
    motion = Column(Integer,nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'))


class Incidents(Base):
    __tablename__ = "incidents"
    
    id = Column(Integer,primary_key=True,nullable=False)
    humidity = Column(Integer,nullable=False)
    temp = Column(Integer,nullable=False)
    gas = Column(Integer,nullable=False)
    motion = Column(Integer,nullable=True)
    status = Column(String,nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'))