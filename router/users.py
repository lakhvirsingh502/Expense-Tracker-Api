from database import get_db
from access_token import create_token, verify_token
from hashing_password import create_hash_password, verify_password
from models import User
from fastapi import FastAPI, Depends, APIRouter,HTTPException
from sqlalchemy.orm import Session
from schema import CreateExpense,CreateUser, CreateLogin

router = APIRouter()

@router.post("/register")
def create_user(st:CreateUser, db:Session=Depends(get_db)):
    existing_user = db.query(User).filter(User.name == st.name).first()
    if existing_user:
        raise HTTPException(
            status_code=401,
            detail = "User already exist."
        )
    hashed = create_hash_password(st.password)
    new_user = User(
        name = st.name,
        password = hashed

    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "message" : "User created successfully."
    }

@router.post("/login")
def User_login(st:CreateLogin,db:Session = Depends(get_db)):
    
    user = db.query(User).filter(User.name == st.name).first()
    password = verify_password(st.password,user.password)
    if user.name != st.name:
        raise HTTPException(
            status_code=404,
            detail = "User not found."
        )
    if not password :
        raise HTTPException(
            status_code=401,
            detail ="Invalid credentials."
        )
    token = create_token(user.id)
    return {
        "Access_Token" : token
    }