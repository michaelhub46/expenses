import pytest
import asyncio
from httpx import AsyncClient
from app.main import app


@pytest.fixture
async def client():
    """Create an async test client."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def sample_expense_data():
    """Sample expense data for testing."""
    return {
        "_id": "507f1f77bcf86cd799439011",
        "year": 2024,
        "month": "January", 
        "vendor_id": "507f1f77bcf86cd799439012",
        "gl_account": "6000",
        "amount": 1500.50
    }


@pytest.fixture
def sample_vendor_data():
    """Sample vendor data for testing."""
    return {
        "_id": "507f1f77bcf86cd799439012",
        "name": "Test Vendor Inc."
    }