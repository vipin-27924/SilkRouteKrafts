from fastapi import FastAPI
from routers import auth

app = FastAPI()

# Include the routes from your folders
app.include_router(auth.router, prefix="/auth")

@app.get("/")
def home():
    return {"status": "Server is running"}
from fastapi.middleware.cors import CORSMiddleware


# Define which "origins" (frontends) are allowed to talk to your backend
origins = [
    "http://127.0.0.1:5500", # Live Server default
    "http://localhost:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # Allows GET, POST, etc.
    allow_headers=["*"], # Allows Authorization headers
)