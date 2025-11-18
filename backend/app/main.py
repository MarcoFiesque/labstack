# backend/app/main.py
from fastapi import FastAPI
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# Configuration DB simple
SQLALCHEMY_DATABASE_URL = "sqlite:///./labstack.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models inline
class VM(Base):
    __tablename__ = "vms"
    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, index=True)
    name = Column(String, index=True)
    cpu = Column(Integer)
    ram = Column(Integer)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="labSpark Multi-Tenant")

# Dependency pour session DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CRUD functions inline
def get_vms(db: Session, tenant_id: int):
    return db.query(VM).filter(VM.tenant_id == tenant_id).all()

def create_vm(db: Session, name: str, cpu: int, ram: int, tenant_id: int):
    db_vm = VM(name=name, cpu=cpu, ram=ram, tenant_id=tenant_id)
    db.add(db_vm)
    db.commit()
    db.refresh(db_vm)
    return db_vm

# Routes simplifiées
@app.get("/vms")
def read_vms(tenant_id: int, db: Session = Depends(get_db)):
    return get_vms(db, tenant_id=tenant_id)

@app.post("/vms")
def create_vm_route(name: str, cpu: int, ram: int, tenant_id: int, db: Session = Depends(get_db)):
    return create_vm(db, name, cpu, ram, tenant_id)

@app.delete("/vms/{vm_id}")
def delete_vm(vm_id: int, tenant_id: int, db: Session = Depends(get_db)):
    vm = db.query(VM).filter(VM.id == vm_id, VM.tenant_id == tenant_id).first()
    if vm:
        db.delete(vm)
        db.commit()
    return {"ok": True}