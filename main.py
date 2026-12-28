from fastapi import FastAPI, status
from api.v1.routes import router as router_v1

app = FastAPI(
    title="User Management API",
    description="Enterprise User Management Platform",
    version="1.0.0",
)


@app.get("/health", status_code=status.HTTP_200_OK, tags=["Health"])
def health_check():
    return {"status": "healthy", "message": "API is running"}


app.include_router(router_v1)
