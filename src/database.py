# Import SQLAlchemy tools for connecting to the database
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

# load_dotenv reads the .env file into environment variables
from dotenv import load_dotenv
import os

# Load the .env file (same as dotenv.config() in TypeScript)
load_dotenv()

# Read the database connection string from .env
DATABASE_URL = os.getenv("DATABASE_URL")

# Create the database engine — this is the actual connection to PostgreSQL
# (equivalent of new Sequelize(DATABASE_URL) in TypeScript)
engine = create_engine(DATABASE_URL)

# SessionLocal is a factory that creates database sessions
# autocommit=False means we control when changes are saved
# autoflush=False means changes are not sent to DB until we commit
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the parent class that all our models (tables) will inherit from
# (equivalent of Model in Sequelize)
Base = declarative_base()

# get_db is a dependency function FastAPI will inject into every route
# It opens a session, hands it to the route, then closes it when done
# (like a middleware that manages the DB connection per request)
def get_db():
    db = SessionLocal()
    try:
        yield db      # 'yield' gives the session to the route
    finally:
        db.close()    # always closes the session, even if an error occurs