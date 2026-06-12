from fastapi import FastAPI
from src import routes, models
from src.database import engine, SessionLocal

app = FastAPI()

# Create database tables
models.Base.metadata.create_all(bind=engine)

# Include routes
app.include_router(routes.router)

@app.on_event("startup")
async def startup_event():
    # Initialize resources if needed
    pass

@app.on_event("shutdown")
async def shutdown_event():
    # Cleanup resources if needed
    pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
