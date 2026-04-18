from pydantic import BaseModel

class FraudRequest(BaseModel):
    amount: float
    frequency: int

class LoanRequest(BaseModel):
    income: float
    credit_score: int