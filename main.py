# FastAPI is the main application class (equivalent of express() in TypeScript)
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

# Import Base and engine to create tables on startup
from src.database import Base, engine

# Import our user router
from src.routes.user_routes import router as user_router

# Import our base exception class
from src.exceptions import AppError

# Create all tables in PostgreSQL automatically on startup
# (equivalent of sequelize.sync({ alter: true }) in TypeScript)
Base.metadata.create_all(bind=engine)

# Create the FastAPI app instance
# (equivalent of const app = express() in TypeScript)
app = FastAPI(
    title="MyPythonAPI",
    description="REST API built with FastAPI, SQLAlchemy and SOLID principles",
    version="1.0.0"
)

# Global exception handler for our custom AppError classes
# (equivalent of the errorHandler middleware in TypeScript)
@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.message}
    )

# Register the user router under /api/users
# (equivalent of app.use('/api/users', userRoutes) in TypeScript)
app.include_router(user_router, prefix="/api/users", tags=["Users"])

# Health check endpoint — useful to confirm the server is running
@app.get("/")
def health_check():
    return {"status": "ok", "message": "MyPythonAPI is running"}