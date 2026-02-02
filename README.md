Backend Setup

Clone the repository

git clone "https://github.com/aditya20554/Lender_Matching_Platform.git"
cd lender-matching-platform

Create and activate virtual environment

cd backend
python -m venv venv

Windows:
venv\Scripts\activate

macOS / Linux:
source venv/bin/activate


Install backend dependencies
pip install -r requirements.txt


Create database - 
Open MySQL or Postgres shell and run:

CREATE DATABASE lender_matching;

Configure database connection

Update the database URL in:

backend/app/core/database.py

Example (MySQL):

DATABASE_URL = "mysql+pymysql://root:password@localhost/lender_matching"

Create database tables

python -m app.create_tables

(Optional) Seed sample lenders and rules

python seed_data.py

Run backend server

uvicorn app.main:app --reload

Backend will be available at:
http://127.0.0.1:8000

Swagger API documentation:
http://127.0.0.1:8000/docs

Frontend : http://localhost:5173/

# Lender Matching Platform

A loan underwriting and lender matching system that evaluates business loan applications against multiple lenders’ credit policies.

This project demonstrates how unstructured lender guidelines can be normalized into structured policy rules and applied consistently to incoming loan applications.

---

## Overview

The system supports:
- Creating loan applications
- Managing lenders and their credit policies
- Running underwriting to determine eligibility and fit
- Explaining why an application was accepted or rejected
- Ranking lenders by match score

The design prioritizes **extensibility, explainability, and clean separation of concerns**.

---

## Tech Stack

### Backend
- Python
- FastAPI
- SQLAlchemy ORM
- MySQL (used locally; schema is database-agnostic)

### Frontend
- React (Vite)
- Axios
- Basic CSS

---

## Architecture Overview

Frontend (React)
|
| REST APIs
v
FastAPI Backend
|
| SQLAlchemy ORM
v
Relational Database




### Backend Modules
- **Applications**: Create and fetch loan applications
- **Lenders**: Manage lenders and their policy rules
- **Underwriting**: Evaluate applications against lender rules
- **Results**: Persist and retrieve underwriting outcomes

---

## Data Model

- **Business**
  - industry
  - state
  - years_in_business
  - annual_revenue

- **LoanRequest**
  - amount
  - term_months
  - equipment_type
  - equipment_year

- **Lender**
  - name

- **PolicyRule**
  - field
  - operator
  - value
  - is_hard_rule
  - weight
  - reason

- **MatchResult**
  - lender_name
  - eligible
  - score
  - reason

---

## Core Flow

1. User creates a loan application
2. Application data is persisted in the database
3. Underwriting is triggered using the stored application
4. Each lender’s rules are evaluated
5. Eligibility, score, and reasons are generated
6. Results are stored and returned to the UI

---

## API Documentation

### Applications
- `POST /applications` – Create application
- `GET /applications/{id}` – Get application

### Lenders & Policies
- `POST /lenders` – Create lender
- `GET /lenders` – List lenders
- `POST /lenders/rules` – Add policy rule
- `POST /lenders/{lender_id}/upload-guidelines` – Upload guideline PDF

### Underwriting
- `POST /underwriting/{loan_request_id}` – Run underwriting

### Results
- `GET /results/{application_id}` – Fetch underwriting results

Swagger UI available at:
http://127.0.0.1:8000/docs