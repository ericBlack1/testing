# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# =========================
# Enable CORS
# =========================
origins = [
    "*",  # Allow all origins (for development). You can restrict this later.
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,            # List of allowed origins
    allow_credentials=True,
    allow_methods=["*"],              # Allow all HTTP methods
    allow_headers=["*"],              # Allow all headers
)

# =========================
# Hardcoded credentials
# =========================
HARDCODED_USERNAME = "obi"
HARDCODED_PASSWORD = "obi2025"

# =========================
# Request model
# =========================
class AuthRequest(BaseModel):
    username: str
    password: str

# =========================
# Authentication endpoint
# =========================
@app.post("/user/authentification")
async def authenticate_user(auth: AuthRequest):
    if auth.username == HARDCODED_USERNAME and auth.password == HARDCODED_PASSWORD:
        return {"success": True, "token": "mock-jwt-token", "user": {"username": auth.username}}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

