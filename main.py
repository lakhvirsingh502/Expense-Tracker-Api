from router import users,expense
from fastapi import FastAPI
app = FastAPI()
app.include_router(users.router)
app.include_router(expense.router)