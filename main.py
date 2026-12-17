from math import isfinite
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(title="QA Demo Calculator")
Number = Annotated[float, Query(allow_inf_nan=False)]


def result(value: float) -> dict[str, float]:
    if not isfinite(value):
        raise HTTPException(status_code=422, detail="Result exceeds numeric range")
    return {"result": value}


@app.get("/")
def welcome():
    return {"result": "Welcome to the QA Demo Calculator"}


@app.get("/health")
def health():
    return {"result": "ok"}


@app.get("/add")
def add(a: Number, b: Number):
    return result(a + b)


@app.get("/subtract")
def subtract(a: Number, b: Number):
    return result(a - b)


@app.get("/multiply")
def multiply(a: Number, b: Number):
    return result(a * b)


@app.get("/divide")
def divide(a: Number, b: Number):
    return result(a / b)
