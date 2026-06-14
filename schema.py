from pydantic import BaseModel

class CreateUser(BaseModel):
    name : str
    password :str

class CreateLogin(BaseModel):
    name : str
    password : str

class CreateExpense(BaseModel):
    amount : str
    description : str
    date : str

class Update(BaseModel):
    amount:str
    description:str
    date:str

class ExpenseResponse(BaseModel):
    name : str
    description:str
    date : str