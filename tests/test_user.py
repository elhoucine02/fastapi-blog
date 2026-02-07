"""
Tests for User endpoints.
"""


class TestUserEndpoints:
    """Test cases for user-related endpoints."""
    
    def test_create_user(self, client, test_user_data):
        """Test user registration."""
        response = client.post("/user/", json=test_user_data)
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == test_user_data["username"]
        assert data["email"] == test_user_data["email"]
        assert "password" not in data
    
    def test_get_user(self, client, test_user_data):
        """Test getting user by ID."""
        # First create a user
        create_response = client.post("/user/", json=test_user_data)
        assert create_response.status_code == 201
        
        # Then get the user
        user_id = create_response.json().get("id", 1)
        response = client.get(f"/user/{user_id}")
        assert response.status_code == 200
    
    def test_get_nonexistent_user(self, client):
        """Test getting a user that doesn't exist."""
        response = client.get("/user/9999")
        assert response.status_code == 404
