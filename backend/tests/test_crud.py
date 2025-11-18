# backend/tests/test_crud.py
import pytest
from app import crud, models, schemas
from app.main import get_db

def test_create_vm(db_session):
    """Test creating a VM"""
    vm_data = schemas.VMCreate(name="Test VM", cpu=2, memory=2048)
    tenant_id = 1
    vm = crud.create_vm(db=db, vm=vm_data, tenant_id=tenant_id)
    assert vm.name == "Test VM"
    assert vm.cpu == 2
    assert vm.memory == 2048
    assert vm.tenant_id == tenant_id

def test_read_vms(db_session):
    """Test reading VMs"""
    tenant_id = 1
    vms = crud.get_vms(db=db, tenant_id=tenant_id)
    assert isinstance(vms, list)
    for vm in vms:
        assert vm.tenant_id == tenant_id

def test_get_vms_empty(db_session):
    """Test reading VMs for a tenant with no VMs"""
    tenant_id = 999  # Assuming this tenant has no VMs
    vms = crud.get_vms(db=db, tenant_id=tenant_id)
    assert len(vms) == 0