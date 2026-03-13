from sqlalchemy import Column, Integer, String
# Column types import pannuvom

from database import Base
# Base class import pannuvom

class User(Base):
# User table create pannum

    __tablename__ = "users"
    # Table name

    id = Column(Integer, primary_key=True, index=True)
    # id column create pannum

    name = Column(String)
    # name column

    age = Column(Integer)
    # age column