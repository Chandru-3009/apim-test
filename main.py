from fastapi import FastAPI
from fastapi import Request
app = FastAPI()


@app.get("/health")
async def health(request: Request):
    """Health check endpoint"""
    print("Health check endpoint called")
    print("headers: ", request.headers)
    return {"status": "healthy"}

