from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controllers.init import *

app = FastAPI()

origins = ["http://localhost:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

app.include_router(authentication_router)

@app.get("/")
def home():
    return {"message": "Start FastAPI on 15.4.2026...."}

@app.get("/klu")
def klu():
    return {"message": "welcome to y25 batch"}