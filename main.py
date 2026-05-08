from fastapi import FastAPI, HTTPException

app = FastAPI(title="ISC Calculator API")

@app.get("/")
def read_root():
    return {"message": "Welcome to the ISC Calculator API! Visit /docs for documentation."}

@app.get("/add")
def add():
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter a second number: "))
    result = num1 + num2
    return f"Addition Result: {result}"

@app.get("/subtract")
def subtract():
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter a second number: "))
    result = num1 - num2
    return f"Subtraction Result: {result}"

@app.get("/multiply")
def multiply():
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter a second number: "))
    result = num1 * num2
    return f"Multiplication Result: {result}"

@app.get("/divide")
def divide(num1: float, num2: float):
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter a second number: "))
    if num2 == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    result = num1 / num2
    return f"Division Result: {result}"