"""
Tests for Blog endpoints.
"""


class TestBlogEndpoints:
    """Test cases for blog-related endpoints."""
    
    def test_get_blogs_unauthorized(self, client):
        """Test getting blogs without authentication."""
        response = client.get("/blog/")
        assert response.status_code == 401
    
    def test_create_blog_unauthorized(self, client, test_blog_data):
        """Test creating blog without authentication."""
        response = client.post("/blog/", json=test_blog_data)
        assert response.status_code == 401
    
    def test_get_single_blog_not_found(self, client):
        """Test getting a blog that doesn't exist."""
        response = client.get("/blog/9999")
        assert response.status_code == 404


class TestAuthEndpoints:
    """Test cases for authentication endpoints."""
    
    def test_login_invalid_credentials(self, client):
        """Test login with invalid credentials."""
        response = client.post(
            "/auth/login",
            data={"username": "wrong@email.com", "password": "wrongpass"}
        )
        assert response.status_code == 401
    
    def test_login_success(self, client, test_user_data):
        """Test successful login flow."""
        # First create a user
        client.post("/user/", json=test_user_data)
        
        # Then login
        response = client.post(
            "/auth/login",
            data={
                "username": test_user_data["email"],
                "password": test_user_data["password"]
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
