import os
os.environ['DATABASE_URL']='sqlite:///./test_travel.db'
from fastapi.testclient import TestClient
from app.main import app
import pytest
@pytest.fixture
def client(): return TestClient(app)
