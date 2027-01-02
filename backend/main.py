from dotenv import load_dotenv
load_dotenv()


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base, get_db

from models import Plant, Profile
import os

from typing import Annotated
from auth import get_current_user_id
from fastapi import Depends

from sqlalchemy.orm import Session


app = FastAPI()

origins = os.getenv("FRONTEND_URL", "http://localhost:5173").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/me")
def me( user_id : Annotated[str ,Depends(get_current_user_id)], db : Annotated[Session, Depends(get_db) ]):
    if (db.get(Profile , user_id ) == None):
        new = Profile(id = user_id)
        db.add(new)
        db.commit()
        db.refresh(new)
    return db.get(Profile , user_id )