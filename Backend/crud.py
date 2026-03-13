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
        
        
def create_user(db: Session, user: schemas.UserCreate):
# db → database session
# user → request data

    db_user = models.User(name=user.name, age=user.age)
    # new user object create pannuvom

    db.add(db_user)
    # DB ku add pannuvom

    db.commit()
    # save pannuvom

    db.refresh(db_user)
    # updated data fetch pannuvom

    return db_user



def create_user(db: Session, user: schemas.UserCreate):
# db → database session
# user → request data

    db_user = models.User(name=user.name, age=user.age)
    # new user object create pannuvom

    db.add(db_user)
    # DB ku add pannuvom

    db.commit()
    # save pannuvom

    db.refresh(db_user)
    # updated data fetch pannuvom

    return db_user

def get_users(db: Session):

    return db.query(models.User).all()



def delete_user(db: Session, user_id: int):

    user = db.query(models.User).filter(models.User.id == user_id).first()
    # id match panna user find pannum

    db.delete(user)
    # delete pannum

    db.commit()


