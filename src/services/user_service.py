# Import Optional and List for type hints
from typing import Optional, List

# Import the interface — service depends on the interface, NOT the concrete class
# This is the Dependency Inversion principle (the D in SOLID)
from src.repositories.user_repository import IUserRepository

# Import our custom exceptions
from src.exceptions import NotFoundError, ValidationError

# Import the User model for return type hints
from src.models.user import User


# UserService contains all the business logic
# It receives the repository through the constructor (Dependency Injection)
# (equivalent of class UserService in TypeScript)
class UserService:

    # Repository is injected here — in production we pass UserRepository,
    # in unit tests we pass a mock repository (no real database needed)
    def __init__(self, user_repository: IUserRepository):
        self.user_repository = user_repository

    # Return all users — no business logic needed here
    def get_all_users(self) -> List[User]:
        return self.user_repository.find_all()

    # Return a single user — throw NotFoundError if not found
    def get_user_by_id(self, id: int) -> User:
        user = self.user_repository.find_by_id(id)
        if not user:
            raise NotFoundError(f"User with id {id} not found")
        return user

    # Create a user — validate inputs first before hitting the database
    def create_user(self, name: str, email: str, role: str = "viewer") -> User:
        if not name:
            raise ValidationError("name is required")
        if not email:
            raise ValidationError("email is required")
        return self.user_repository.create(name, email, role)

    # Update a user — throw NotFoundError if the user does not exist
    def update_user(self, id: int, name: Optional[str] = None, email: Optional[str] = None, role: Optional[str] = None) -> User:
        user = self.user_repository.update(id, name, email, role)
        if not user:
            raise NotFoundError(f"User with id {id} not found")
        return user

    # Delete a user — throw NotFoundError if the user does not exist
    def delete_user(self, id: int) -> bool:
        result = self.user_repository.delete(id)
        if not result:
            raise NotFoundError(f"User with id {id} not found")
        return result