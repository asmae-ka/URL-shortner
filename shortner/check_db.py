#this file checks the connection is done properly before we do more in the code
from database import engine
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

#sql WITH clause
try:
    with engine.connect() as connection:    #requests a db connection and assigns it to connection var.
        result = connection.execute(text("SELECT 1"))  # returns a SQLAlchemy Result
        print(result.scalar())                         #returns the first column of the first row
except SQLAlchemyError as e:
    print("Database is not connected")
    print(e)

