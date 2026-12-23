# Database connection layer.
#
# Everything that touches the database goes through this file:
#   - `engine`       : the actual connection/pool to the DB
#   - `SessionLocal` : a factory that hands out short-lived Session objects
#   - `Base`         : the parent class every table model (in models.py) inherits
#   - `get_db()`     : a FastAPI dependency that gives an endpoint one session
#                      and reliably closes it afterwards
#
# The same code runs against SQLite locally and PostgreSQL in production. The
# only thing that changes is the DATABASE_URL environment variable -- we never
# hardcode a connection string.

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase


# ---------------------------------------------------------------------------
# 1. Connection string
# ---------------------------------------------------------------------------
# Read DATABASE_URL from the environment. If it isn't set (i.e. local dev),
# fall back to a SQLite file sitting next to this code.
#
# TODO: give os.environ.get a second argument so the default is
#       "sqlite:///./pepper.db"
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///./pepper.db")


# ---------------------------------------------------------------------------
# 2. Engine
# ---------------------------------------------------------------------------
# SQLite refuses to let a connection be used by a thread other than the one
# that created it. FastAPI handles requests on a pool of threads, so we have to
# switch that check off for SQLite. PostgreSQL has no such restriction and will
# error if you pass it this argument -- so it must be conditional on the URL.
#
# TODO: set connect_args to {"check_same_thread": False} when DATABASE_URL
#       starts with "sqlite", otherwise an empty dict {}
connect_args = (
    {"check_same_thread": False} 
    if DATABASE_URL.startswith("sqlite") else {}
)

# TODO: engine = create_engine(DATABASE_URL, connect_args=connect_args)
engine = create_engine(DATABASE_URL, connect_args=connect_args)


# ---------------------------------------------------------------------------
# 3. Session factory
# ---------------------------------------------------------------------------
# Calling SessionLocal() gives you a new Session -- think of it as one
# "conversation" with the database for the life of a single request.
#
# TODO: SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
SessionLocal = sessionmaker(engine)


# ---------------------------------------------------------------------------
# 4. Declarative base
# ---------------------------------------------------------------------------
# Every model in models.py will be written as `class User(Base): ...`.
# SQLAlchemy collects those subclasses onto Base.metadata, which is what
# main.py's create_all() reads.
class Base(DeclarativeBase):
    pass


# ---------------------------------------------------------------------------
# 5. Request-scoped session dependency
# ---------------------------------------------------------------------------
# Endpoints will declare `db: Session = Depends(get_db)`. FastAPI runs this
# function, keeps the yielded value for the duration of the request, then
# resumes it (running the `finally`) once the response is sent.
#
# TODO (understand, don't change): why is this `yield db` and not `return db`?
#       Hint: `return` would close the session in `finally` immediately, before
#       the endpoint ever uses it.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
