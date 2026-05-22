from fastapi import FastAPI ,APIRouter
from src.controllers.calc import Calculator
from pydantic import BaseModel

class CalcInput(BaseModel):
    a: int
    b: int
    c: str

calc = Calculator()

router = APIRouter(
    prefix="/calc",
    tags=["calc"]
)

@router.post("/plus")
def plus(input: CalcInput):
    return {
        "result": calc.plus(input.a, input.b),
        "message": input.c
        }
