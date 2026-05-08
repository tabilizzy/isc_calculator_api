
## ISC Calculator API
A lightweight, production-ready Calculator API built with FastAPI and deployed on Render.

##  Live Demo
Public API URL: [http://127.0.0.1:8000]
## Features

- Arithmetic Operations: Endpoints for Addition, Subtraction, Multiplication, and Division.
- Error Handling: Built-in validation to prevent division by zero.

## 📂 Project Structure

isc_calculator_api/
├── main.py              # FastAPI application logic
├── requirements.txt     # List of project dependencies
├── .gitignore           # Files to exclude from Git (venv, __pycache__)
└── README.md            # Project documentation

##  Local Setup
   
   - Set up a virtual environment:
   
   python -m venv venv
   source venv/bin/activate
   
   - Install dependencies:
   
   pip install -r requirements.txt
   
   - Run the API:
   
   uvicorn main:app --reload
   
   The API will be available at http://127.0.0.1:8000.

##  API Usage & Examples## 1. Addition

- Endpoint: GET /add
- Params: num1, num2
- See photo demonstration in photo folder

## 2. Division (with Error Handling)

* Endpoint: GET /divide
* Example: {"detail": "Cannot divide by zero"} (400 Bad Request)
- See photo demonstration in photo folder

## Deployment
This API is deployed on Render using the following configuration:
- Start Command: uvicorn main:app --reload



