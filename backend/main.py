# The FastAPI application object. Uvicorn loads this as "main:app", and every
# route we add later is registered on it.
from fastapi import FastAPI

# `engine` is our connection to the database; `Base` is the class every table
# model inherits from. Both are defined in database.py.
from database import engine, Base, get_db

from models import Plant, Profile
import os
from dotenv import load_dotenv
load_dotenv()

from typing import Annotated
from auth import get_current_user_id
from fastapi import Depends

from sqlalchemy.orm import Session
# Once models.py exists, import it here (e.g. `import models`) BEFORE the
# create_all() call below. Importing the module is what registers each table on
# `Base.metadata`; if we skip it, create_all() has nothing to create.


app = FastAPI()

# Dev-only convenience: on startup, create any tables that don't exist yet.
# This is fine while the database is throwaway. Real schema changes (adding a
# column to an existing table, etc.) will move to migration tooling later --
# create_all() never ALTERs a table it has already created.
Base.metadata.create_all(bind=engine)


@app.get("/health")
def health_check():
    # A cheap endpoint that just proves the server is up and responding.
    # This is build step 1's "health check working".
    return {"status": "ok"}

@app.get("/me")
def me( user_id : Annotated[str ,Depends(get_current_user_id)], db : Annotated[Session, Depends(get_db) ]):
    if (db.get(Profile , user_id ) == None):
        new = Profile(id = user_id)
        db.add(new)
        db.commit()
        db.refresh(new)
    return db.get(Profile , user_id )