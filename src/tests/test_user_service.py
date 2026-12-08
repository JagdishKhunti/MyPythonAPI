# Python's built-in test framework — no extra libraries needed
import unittest

# Import the service we want to test
from src.services.user_service import UserService

# Import the interface to create a mock repository
from src.repositories.user_repository import IUserRepository

# Import our custom exceptions to check they are raised correctly
from src.exceptions import NotFoundError, ValidationError

# Import the User model for mock return values
from src.models.user import User

# Import Optional for type hints
from typing import Optional, List


# MockUserRepository is a fake repository — no real database
# It returns fixed data so we can test the service logic in isolation
# (identical concept to the mock repository in your TypeScript tests)
class MockUserRepository(IUserRepository):

    def find_all(self) -> List[User]:
        # Always returns two fixed users
        user1 = User(id=1, name="Jagdish", email="jagdish@example.com", role="admin")
        user2 = User(id=2, name="John", email="john@example.com", role="viewer")
        return [user1, user2]

    def find_by_id(self, id: int) -> Optional[User]:
        # Returns a user only if id is 1, otherwise None
        if id == 1:
            return User(id=1, name="Jagdish", email="jagdish@example.com", role="admin")
        return None

    def create(self, name: str, email: str, role: str = "viewer") -> User:
        # Simulates creating a user and returns it with id=3
        return User(id=3, name=name, email=email, role=role)

    def update(self, id: int, name: Optional[str], email: Optional[str], role: Optional[str]) -> Optional[User]:
        # Returns updated user only if id is 1, otherwise None
        if id == 1:
            return User(
                id=1,
                name=name or "Jagdish",
                email=email or "jagdish@example.com",
                role=role or "admin"
            )
        return None

    def delete(self, id: int) -> bool:
        # Returns True only if id is 1
        return id == 1


# TestUserService contains all our unit tests
# Each method starting with 'test_' is run automatically
class TestUserService(unittest.TestCase):

    def setUp(self):
        # setUp runs before every test — creates a fresh service with mock repository
        self.service = UserService(MockUserRepository())

    # --- get_all_users ---

    def test_get_all_users_returns_all_users(self):
        users = self.service.get_all_users()
        self.assertEqual(len(users), 2)
        self.assertEqual(users[0].name, "Jagdish")

    # --- get_user_by_id ---

    def test_get_user_by_id_returns_user_when_found(self):
        user = self.service.get_user_by_id(1)
        self.assertEqual(user.name, "Jagdish")
        self.assertEqual(user.email, "jagdish@example.com")

    def test_get_user_by_id_raises_not_found_when_missing(self):
        with self.assertRaises(NotFoundError):
            self.service.get_user_by_id(999)

    # --- create_user ---

    def test_create_user_successfully(self):
        user = self.service.create_user("Jane", "jane@example.com", "viewer")
        self.assertEqual(user.name, "Jane")
        self.assertEqual(user.email, "jane@example.com")

    def test_create_user_raises_validation_error_if_name_missing(self):
        with self.assertRaises(ValidationError):
            self.service.create_user("", "test@test.com")

    def test_create_user_raises_validation_error_if_email_missing(self):
        with self.assertRaises(ValidationError):
            self.service.create_user("Test", "")

    # --- update_user ---

    def test_update_user_successfully(self):
        user = self.service.update_user(1, name="Jagdish Updated")
        self.assertEqual(user.name, "Jagdish Updated")

    def test_update_user_raises_not_found_when_missing(self):
        with self.assertRaises(NotFoundError):
            self.service.update_user(999, name="Ghost")

    # --- delete_user ---

    def test_delete_user_successfully(self):
        result = self.service.delete_user(1)
        self.assertTrue(result)

    def test_delete_user_raises_not_found_when_missing(self):
        with self.assertRaises(NotFoundError):
            self.service.delete_user(999)


# Run the tests when this file is executed directly
if __name__ == "__main__":
    unittest.main()