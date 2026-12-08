# ABC and abstractmethod let us define an interface in Python
# (Python has no 'interface' keyword like TypeScript — we use Abstract Base Classes instead)
from abc import ABC, abstractmethod

# Optional means the value can be the type OR None (equivalent of T | null in TypeScript)
from typing import Optional, List

# Import the User model
from src.models.user import User

# Import SQLAlchemy session type for type hints
from sqlalchemy.orm import Session


# IUserRepository is our interface — defines WHAT methods must exist
# Any class that inherits from this MUST implement all abstract methods
# (equivalent of interface IUserRepository in TypeScript)
class IUserRepository(ABC):

    @abstractmethod
    def find_all(self) -> List[User]:
        pass

    @abstractmethod
    def find_by_id(self, id: int) -> Optional[User]:
        pass

    @abstractmethod
    def create(self, name: str, email: str, role: str = "viewer") -> User:
        pass

    @abstractmethod
    def update(self, id: int, name: Optional[str], email: Optional[str], role: Optional[str]) -> Optional[User]:
        pass

    @abstractmethod
    def delete(self, id: int) -> bool:
        pass


# UserRepository is the real implementation that talks to PostgreSQL
# It inherits from IUserRepository and implements all the abstract methods
# (equivalent of class UserRepository implements IUserRepository in TypeScript)
class UserRepository(IUserRepository):

    # The session is injected via the constructor — same DI pattern as TypeScript
    def __init__(self, db: Session):
        self.db = db

    # Fetch all users from the database
    def find_all(self) -> List[User]:
        return self.db.query(User).all()

    # Fetch a single user by their ID — returns None if not found
    def find_by_id(self, id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == id).first()

    # Insert a new user row into the database
    def create(self, name: str, email: str, role: str = "viewer") -> User:
        user = User(name=name, email=email, role=role)  # create the object
        self.db.add(user)       # stage it (like git add)
        self.db.commit()        # save to database (like git commit)
        self.db.refresh(user)   # reload from DB so we get the generated id
        return user

    # Update an existing user — only updates fields that are provided
    def update(self, id: int, name: Optional[str], email: Optional[str], role: Optional[str]) -> Optional[User]:
        user = self.db.query(User).filter(User.id == id).first()
        if not user:
            return None
        if name is not None:
            user.name = name
        if email is not None:
            user.email = email
        if role is not None:
            user.role = role
        self.db.commit()        # save changes
        self.db.refresh(user)   # reload updated data
        return user

    # Delete a user by ID — returns True if deleted, False if not found
    def delete(self, id: int) -> bool:
        user = self.db.query(User).filter(User.id == id).first()
        if not user:
            return False
        self.db.delete(user)
        self.db.commit()
        return True