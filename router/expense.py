from database import get_db
from access_token import create_token, verify_token
from hashing_password import create_hash_password, verify_password
from models import User, Expense
from fastapi import FastAPI, Depends, APIRouter,HTTPException
from sqlalchemy.orm import Session
from schema import CreateExpense,CreateUser, CreateLogin,Update,ExpenseResponse
from authorization import get_user

router = APIRouter()

@router.post("/expenses")

def create_expenses(st:CreateExpense,data = Depends(get_user),db:Session=Depends(get_db)):

    user = data
    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User Not Found."
        )
    new_expense = Expense(
        amount = st.amount,
        description = st.description,
        date = st.date
    )
    user.expenses.append(new_expense)
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return {
        "message" : "Expense created Successfully."
    }

@router.put("/update/{id}")
def update(id:int,st:Update,data = Depends(get_user),db:Session=Depends(get_db)):
    current_user = data
    if current_user is None :
        raise HTTPException(
            status_code=404,
            detail="User Not found."
        )
    expense = db.query(Expense).filter(Expense.id == id,Expense.user_id==current_user.id).first()
   
    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found."
        )
    expense.amount = st.amount
    expense.description = st.description
    expense.date = st.date
    db.commit()
    db.refresh(expense)
    return {
        "message":"updated Successfully."
    }

@router.delete("/delete/{id}")
def dlt(id:int,data = Depends(get_user),db:Session=Depends(get_db)):
    current_user = data
    if current_user is None :
        raise HTTPException(
            status_code=404,
            detail="User Not found."
        )
    expense = db.query(Expense).filter(Expense.id == id,Expense.user_id==current_user.id).first()
   
    if expense is None:
        raise HTTPException(
            status_code=404,
            detail = "expense not found."
        )
    db.delete(expense)
    
    db.commit()
    return {
        "message":"deleted successfully."
    }

    
@router.get("/show/expenses", response_model=ExpenseResponse)
def show(data = Depends(get_user),db:Session=Depends(get_db)):
    user = data
    if user is None:
        raise HTTPException(
            status_code=404,
            detail = "User not found."
        )  
    expenses = db.query(Expense).filter(Expense.user_id == user.id).all()
    
    return expenses
@router.get("/expenses/summary")
def summary(current_user = Depends(get_user),db:Session=Depends(get_db)):
    expenses = db.query(Expense).filter(Expense.user_id==current_user.id).all()
    total = sum(float(expense.amount) for expense in expenses)
    return total








