from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

#enabling cors (important for react)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],# in production use specific domain
    allow_credentials = True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#creating a data model
class User(BaseModel):
    name:str
    age:int

@app.get("/")
def read_root():
    return {"message":"FastAPI is running"}

@app.post("/user")
def create_user(user:User):
    return{
        "message":f"Hello {user.name}, you are {user.age} years old!"
    }