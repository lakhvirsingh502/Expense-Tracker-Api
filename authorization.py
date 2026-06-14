from fastapi.security import HTTPBearer
from database import  get_db
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException
from access_token import verify_token
from models import User
security = HTTPBearer()

def get_user(credentials = Depends(security) ,db:Session=Depends(get_db)):
    token = credentials.credentials
    data = verify_token(token)
    user = db.query(User).filter(User.id==data["user_id"]).first()
    if user is None:
        raise HTTPException(
            status_code=404,
            detail = "User Not found."
        )
    return user