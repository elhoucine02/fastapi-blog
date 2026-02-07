"""
Centralized messages for API responses.
All error and success messages in one place for consistency and easy maintenance.
"""


class ErrorMessages:
    """Error messages for HTTP exceptions."""
    
    # Blog errors
    BLOG_NOT_FOUND = "Blog with id {id} not found"
    BLOG_NOT_AVAILABLE = "Blog with id {id} is not available"
    BLOG_FORBIDDEN_EDIT = "Blog with id {id} can't be edited by this user (not the creator)"
    BLOG_FORBIDDEN_DELETE = "Blog with id {id} can't be deleted by this user (not the creator)"
    
    # User errors
    USER_NOT_FOUND = "User with id {id} not found"
    USER_EMAIL_EXISTS = "User with email {email} already exists"
    USER_USERNAME_EXISTS = "User with username {username} already exists"
    
    # Auth errors
    INVALID_CREDENTIALS = "Invalid credentials"
    CREDENTIALS_VALIDATION_FAILED = "Could not validate credentials"
    TOKEN_EXPIRED = "Token has expired"
    

class SuccessMessages:
    """Success messages for API responses."""
    
    # Blog success
    BLOG_CREATED = "Blog created successfully"
    BLOG_UPDATED = "Blog with id {id} updated successfully"
    BLOG_DELETED = "Blog with id {id} deleted successfully"
    
    # User success
    USER_CREATED = "User created successfully"
    USER_UPDATED = "User with id {id} updated successfully"
