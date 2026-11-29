from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)

    asset_tag = Column(String)
    serial_number = Column(String)
    device_type = Column(String)
    manufacturer = Column(String)
    model = Column(String)
    status = Column(String)
    assigned_to = Column(String)
    country = Column(String)
    purchase_date = Column(String)
    warranty_end = Column(String)
    cost = Column(Float)