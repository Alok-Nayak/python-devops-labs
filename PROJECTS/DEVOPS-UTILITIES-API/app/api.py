from fastapi import FastAPI
from routers import metrics, aws

app = FastAPI(
    title="Internal DevOps Utilites API",
    description="This is an Internal API Utilities App for Monitoring metrics, AWS Usage, Log Analysis, etc...",
    version="1.0.1",
    docs_url="/docs",
    redoc_url="/redoc"
)

@app.get("/")
def hello():
    """
        This is a Hello API, Just for testing
    """
    return{"message":"Hello Dosto"}

app.include_router(metrics.router)
app.include_router(aws.router, prefix="/aws")