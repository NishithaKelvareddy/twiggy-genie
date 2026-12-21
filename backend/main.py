from fastapi import FastAPI

app = FastAPI(
    title="Twiggy Genie",
    description="AI Food Ordering Assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Twiggy Genie! How can I help you today?"
    }

@app.get("/health")
def health():
    return {
        "status": "running"
    }
  
