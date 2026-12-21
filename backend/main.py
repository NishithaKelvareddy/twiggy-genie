from fastapi import FastAPI
from tools import get_restaurants, search_restaurants

app = FastAPI(
    title="Twiggy Genie",
    description="AI Food Ordering Assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Twiggy Genie!",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/restaurants")
def restaurants():
    return get_restaurants()

@app.get("/search")
def search(q: str):
    return search_restaurants(q)
