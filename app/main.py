from fastapi import FastAPI
from app.routes import customers,payments,refunds

app=FastAPI()

app.include_router(customers.router)
app.include_router(payments.router)
app.include_router(refunds.router)