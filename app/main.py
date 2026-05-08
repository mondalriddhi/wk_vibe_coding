from fastapi import FastAPI
from app.database import engine, Base
from app.routers import resources

# Create all tables in the database
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Cloud Cost Optimizer API",
    description="API for ingesting billing data, optimizing costs, and remediating waste.",
    version="1.0.0"
)

app.include_router(resources.router, prefix="/api/v1", tags=["Resources & Optimization"])

@app.get("/")
def root():
    return {"message": "Cloud Cost Optimizer Engine is running"}
