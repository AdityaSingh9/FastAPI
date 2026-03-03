#database.py will help to create the URL string which will connect our fastAPI app to our new DB
#SQL Alchemy - its an ORM (Object Relation Mapping) that will be used by our fastAPI app to create and connect with data base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

#dont hardcode in real time
SQLALCHEMY_DATABASE_URL = 'postgresql://username:password@hostNameOrIPaddress/DBname' 

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()

#yield allows a function to return a value temporarily, pause execution, and resume later, which is perfect for managing resources like database connections.
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()