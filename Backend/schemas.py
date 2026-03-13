from pydantic import BaseModel
# Data validation library

class UserCreate(BaseModel):
# API request validation

    name: str
    # name string

    age: int
    # age integer


class User(UserCreate):
# Response model

    id: int

    class Config:
        orm_mode = True