# Column and types needed to define the table structure
from sqlalchemy import Column, Integer, String

# Import Base from database.py — all models must inherit from it
from src.database import Base

# User class represents the 'users' table in PostgreSQL
# Inheriting from Base tells SQLAlchemy this is a database model
# (equivalent of User.init({...}, { sequelize, tableName: 'users' }) in TypeScript)
class User(Base):

    # Tell SQLAlchemy the actual table name in the database
    __tablename__ = "users"

    # Primary key — auto-increments with each new user
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Name column — cannot be empty (allowNull: false in Sequelize)
    name = Column(String, nullable=False)

    # Email column — must be unique across all rows
    email = Column(String, nullable=False, unique=True)

    # Role column — defaults to 'viewer' if not provided
    role = Column(String, default="viewer")

    # __repr__ is like toString() — useful for debugging
    def __repr__(self):
        return f"<User id={self.id} name={self.name} email={self.email} role={self.role}>"