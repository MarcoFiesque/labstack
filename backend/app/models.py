from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class VM(Base):
    __tablename__ = "vms"
    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, index=True)  # multi-tenant
    name = Column(String, index=True)
    cpu = Column(Integer)
    ram = Column(Integer)
    disk = Column(Integer)
    ip_address = Column(String)
    notes = Column(String)
