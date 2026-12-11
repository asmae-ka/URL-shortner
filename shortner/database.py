#This file connects to our db and manages it
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Loads variables from .env into the environment
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set. Check your .env file.")

# Database engine(or storage engine)is the core software component that creates, reads, updates, and deletes data inside a database
engine = create_engine(DATABASE_URL,  
                       echo=True,          #SQLAlchemy prints the SQL query in your terminal. Useful in development, should be disabled in prod
                       pool_pre_ping=True)


#The SessionMaker is a tool that creates new SQLAlchemy Session objects.
SessionLocal = sessionmaker(
    autocommit=False,     #do not commit changes in db automatically. Need to be done manually
    autoflush=False,
    bind=engine
)

# Base tells SQLAlchemy: "Classes inheriting from me can be used to define database models"
Base = declarative_base()

# gives each request its own session and always closes it
def get_db():
    db = SessionLocal()
    try:
        yield db      # the route uses the session here
    finally:
        db.close()    # runs after the route finishes, even on error