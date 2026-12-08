# MyPythonAPI

A RESTful API built with **FastAPI**, **SQLAlchemy** and **PostgreSQL**, following **SOLID principles**.

Built as a practice project to demonstrate clean architecture in Python, mirroring the same patterns used in the TypeScript/Express [MyBackendAPI](https://github.com/YOUR_USERNAME/MyBackendAPI) project.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Language |
| FastAPI | Web framework (equivalent of Express) |
| SQLAlchemy | ORM (equivalent of Sequelize) |
| PostgreSQL | Database |
| psycopg2 | PostgreSQL driver |
| Pydantic | Request/response validation |
| Uvicorn | ASGI server (equivalent of nodemon) |
| pytest | Unit testing |

---

## Project Structure

```
MyPythonAPI/
├── src/
│   ├── models/
│   │   └── user.py          # SQLAlchemy User model (database table)
│   ├── repositories/
│   │   └── user_repository.py  # IUserRepository interface + UserRepository
│   ├── services/
│   │   └── user_service.py  # Business logic with dependency injection
│   ├── routes/
│   │   └── user_routes.py   # FastAPI router + Pydantic schemas
│   ├── tests/
│   │   └── test_user_service.py  # Unit tests with mock repository
│   ├── database.py          # SQLAlchemy engine + session + Base
│   └── exceptions.py        # Custom exception classes
├── main.py                  # FastAPI app entry point
├── .env                     # Environment variables (not committed)
└── requirements.txt         # Python dependencies
```

---

## Key Patterns

### Repository Pattern
Separates database access from business logic. The `UserRepository` implements `IUserRepository`, keeping the service layer decoupled from the database.

### Dependency Injection
The `UserService` receives an `IUserRepository` via its constructor. In production, the real repository is injected. In unit tests, a mock repository is injected — no real database needed.

### Custom Exceptions
A base `AppError` class carries a message and HTTP status code. Specific errors (`NotFoundError`, `ValidationError`, `UnauthorisedError`, `ForbiddenError`) extend it, keeping error handling consistent across the whole API.

---

## Getting Started

### Prerequisites
- Python 3.10+
- PostgreSQL running locally
- pgAdmin 4 (optional, for viewing data)

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/MyPythonAPI.git
cd MyPythonAPI

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your PostgreSQL password
```

### Create the database
Create a database called `pythonapi` in PostgreSQL (via pgAdmin or psql).

### Run the server

```bash
uvicorn main:app --reload
```

Server runs on **http://localhost:8000**

### Swagger UI
FastAPI generates interactive API documentation automatically:

**http://localhost:8000/docs**

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/users/` | Get all users |
| POST | `/api/users/` | Create a new user |
| GET | `/api/users/{id}` | Get user by ID |
| PUT | `/api/users/{id}` | Update a user |
| DELETE | `/api/users/{id}` | Delete a user |
| GET | `/` | Health check |

---

## Running Tests

```bash
pytest src/tests/test_user_service.py -v
```

10 unit tests covering happy paths and error cases — all run without a real database using a mock repository.

---

## Environment Variables

| Variable | Description |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string |

Example:
```
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/pythonapi
```