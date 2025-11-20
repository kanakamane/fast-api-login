from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# 1. Define the request body structure
class LoginRequest(BaseModel):
    email: str
    password: str


# 2. Define the response structure (optional but clean)
class LoginResponse(BaseModel):
    success: bool
    message: str


# 3. Implement the /login POST endpoint
@app.post("/login", response_model=LoginResponse)
def login(credentials: LoginRequest):
    # Validation logic:
    if credentials.email == "test@example.com" and credentials.password == "123456":
        return {
            "success": True,
            "message": "Login successful"
        }
    else:
        return {
            "success": False,
            "message": "Invalid credentials"
        }
