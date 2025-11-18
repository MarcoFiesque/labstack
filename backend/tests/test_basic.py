import pytest
from fastapi.testclient import TestClient
from app.main import app

def test_pytest_works():
    """Test que pytest fonctionne"""
    assert 1 + 1 == 2

def test_imports():
    """Test que les imports principaux fonctionnent"""
    try:
        from app.main import app
        from app.models import Resource
        assert True
    except ImportError as e:
        assert False, f"Import error: {e}"