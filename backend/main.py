from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


users = [
    {"id": 1, "name": "Guna"},
    {"id": 2, "name": "rakshi"},
    {"id": 3, "name": "jash"}
]

@app.get("/users")
def get_users():
    return users