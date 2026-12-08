# Base exception class for all our custom errors
# Equivalent of AppError in TypeScript
class AppError(Exception):
    def __init__(self, message: str, status_code: int):
        super().__init__(message)   # pass message to Python's built-in Exception
        self.message = message
        self.status_code = status_code

# Raised when a resource is not found — maps to HTTP 404
class NotFoundError(AppError):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, 404)

# Raised when input data is invalid — maps to HTTP 400
class ValidationError(AppError):
    def __init__(self, message: str = "Invalid input"):
        super().__init__(message, 400)

# Raised when a request has no valid credentials — maps to HTTP 401
class UnauthorisedError(AppError):
    def __init__(self, message: str = "Unauthorised"):
        super().__init__(message, 401)

# Raised when a user is logged in but not allowed to do this — maps to HTTP 403
class ForbiddenError(AppError):
    def __init__(self, message: str = "Forbidden"):
        super().__init__(message, 403)