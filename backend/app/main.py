from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="labSpark Multi-Tenant")

# Dependency pour session DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CRUD VM
@app.get("/vms", response_model=list[schemas.VM])
def read_vms(tenant_id: int, db: Session = Depends(get_db)):
    return crud.get_vms(db, tenant_id=tenant_id)

@app.post("/vms", response_model=schemas.VM)
def create_vm(vm: schemas.VMCreate, tenant_id: int, db: Session = Depends(get_db)):
    return crud.create_vm(db=db, vm=vm, tenant_id=tenant_id)

@app.put("/vms/{vm_id}", response_model=schemas.VM)
def update_vm(vm_id: int, vm: schemas.VMUpdate, tenant_id: int, db: Session = Depends(get_db)):
    return crud.update_vm(db=db, vm_id=vm_id, vm=vm, tenant_id=tenant_id)

@app.delete("/vms/{vm_id}")
def delete_vm(vm_id: int, tenant_id: int, db: Session = Depends(get_db)):
    crud.delete_vm(db=db, vm_id=vm_id, tenant_id=tenant_id)
    return {"ok": True}
