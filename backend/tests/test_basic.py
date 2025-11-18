import pytest
from fastapi.testclient import TestClient
from app import crud, models, schemas
from app.main import app

def test_pytest_works():
    assert 1 + 1 == 2

client = TestClient(app)


def test_api_root():
    response = client.get("/")
    assert response.status_code in [200, 400]
    