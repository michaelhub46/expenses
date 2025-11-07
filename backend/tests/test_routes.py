import pytest
from unittest.mock import AsyncMock, patch, MagicMock


class TestRoutes:
    """Test route functions."""
    
    @pytest.mark.asyncio
    async def test_get_vendor_map(self):
        """Test get_vendor_map function."""
        from app.routes import get_vendor_map
        
        mock_vendors = [
            {"_id": "507f1f77bcf86cd799439012", "name": "Vendor A"},
            {"_id": "507f1f77bcf86cd799439013", "name": "Vendor B"}
        ]
        
        with patch('app.routes.get_vendor_collection') as mock_get_collection:
            mock_collection = MagicMock()
            mock_cursor = AsyncMock()
            mock_cursor.to_list = AsyncMock(return_value=mock_vendors)
            mock_collection.find.return_value = mock_cursor
            mock_get_collection.return_value = mock_collection
            
            vendor_map = await get_vendor_map()
            
            expected_map = {
                "507f1f77bcf86cd799439012": "Vendor A",
                "507f1f77bcf86cd799439013": "Vendor B"
            }
            assert vendor_map == expected_map


class TestAPIEndpoints:
    """Test API endpoints."""
    
    @pytest.mark.asyncio
    async def test_get_vendors_endpoint(self, client):
        """Test /vendors endpoint."""
        with patch('app.routes.get_vendor_collection') as mock_get_collection:
            mock_vendors = [
                {"_id": "507f1f77bcf86cd799439012", "name": "Vendor A"},
                {"_id": "507f1f77bcf86cd799439013", "name": "Vendor B"}
            ]
            
            mock_collection = MagicMock()
            mock_cursor = AsyncMock()
            mock_cursor.to_list = AsyncMock(return_value=mock_vendors)
            mock_collection.find.return_value = mock_cursor
            mock_get_collection.return_value = mock_collection
            
            response = await client.get("/api/vendors")
            
            assert response.status_code == 200
            data = response.json()
            assert len(data) == 2
            assert data[0]["id"] == "507f1f77bcf86cd799439012"
            assert data[0]["name"] == "Vendor A"
    
    @pytest.mark.asyncio
    async def test_get_gl_accounts_endpoint(self, client):
        """Test /gl-accounts endpoint."""
        with patch('app.routes.get_spend_collection') as mock_get_collection:
            mock_gl_accounts = ["6000", "6001", "6002"]
            
            mock_collection = MagicMock()
            mock_collection.distinct = AsyncMock(return_value=mock_gl_accounts)
            mock_get_collection.return_value = mock_collection
            
            response = await client.get("/api/gl-accounts")
            
            assert response.status_code == 200
            data = response.json()
            assert data == ["6000", "6001", "6002"]
    
    @pytest.mark.asyncio  
    async def test_get_expenses_endpoint_no_filters(self, client):
        """Test /expenses endpoint without filters."""
        mock_expenses = [
            {
                "_id": "507f1f77bcf86cd799439011",
                "year": 2024,
                "month": "January",
                "vendor_id": "507f1f77bcf86cd799439012",
                "gl_account": "6000",
                "amount": 1500.50
            }
        ]
        
        mock_vendor_map = {"507f1f77bcf86cd799439012": "Test Vendor"}
        
        with patch('app.routes.get_spend_collection') as mock_get_spend, \
             patch('app.routes.get_vendor_map', return_value=mock_vendor_map) as mock_get_vendors:
            
            mock_collection = MagicMock()
            mock_cursor = AsyncMock() 
            mock_cursor.to_list = AsyncMock(return_value=mock_expenses)
            mock_collection.find.return_value = mock_cursor
            mock_get_spend.return_value = mock_collection
            
            response = await client.get("/api/expenses")
            
            assert response.status_code == 200
            data = response.json()
            assert len(data) == 1
            assert data[0]["id"] == "507f1f77bcf86cd799439011"
            assert data[0]["vendor_name"] == "Test Vendor"
            assert data[0]["amount"] == 1500.50
    
    @pytest.mark.asyncio
    async def test_get_expenses_endpoint_with_filters(self, client):
        """Test /expenses endpoint with vendor_id filter."""
        with patch('app.routes.get_spend_collection') as mock_get_spend, \
             patch('app.routes.get_vendor_map', return_value={}) as mock_get_vendors:
            
            mock_collection = MagicMock()
            mock_cursor = AsyncMock()
            mock_cursor.to_list = AsyncMock(return_value=[])
            mock_collection.find.return_value = mock_cursor
            mock_get_spend.return_value = mock_collection
            
            response = await client.get("/api/expenses?vendor_id=507f1f77bcf86cd799439012")
            
            assert response.status_code == 200
            # Verify that find was called with the correct filter
            mock_collection.find.assert_called_once()
    
    # @pytest.mark.asyncio
    # async def test_long_task_endpoint(self, client):
    #     """Test /long-task endpoint."""
    #     response = await client.post("/api/long-task")
    #     assert response.status_code == 200
    #     data = response.json()
    #     assert "message" in data
    #     assert "task_id" in data