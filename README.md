# Cyber Intelligence System

## Overview
Cyber Intelligence System is a backend application designed to collect, analyze, and monitor potential risks from web sources. It simulates real-world cybersecurity workflows, including data extraction, risk analysis, authentication, logging, and data persistence.

## Features
- Automated data collection from web sources
- Risk analysis based on predefined rules
- REST API built with FastAPI
- Authentication using JWT tokens
- Protected endpoints
- Persistent storage using SQLite
- Activity logging system
- Analytical dashboard endpoint

## Architecture
The system follows a modular architecture:

- collector: Handles data extraction
- analyzer: Processes and evaluates risk
- database: Manages persistence
- auth: Handles authentication and security
- utils: Logging and utilities
- main: API entry point

## Technologies
- Python
- FastAPI
- SQLite
- JWT (python-jose)
- Passlib (bcrypt)
- BeautifulSoup
- Uvicorn

## Installation

Clone the repository:

git clone https://github.com/arthurdnz-dev/Cyber-Automation-Intelligence-System.git  
cd cyber-intelligence-system

Install dependencies:

pip install -r requirements.txt

## Running the application

uvicorn app.main:app --reload

Access API documentation:

http://127.0.0.1:8000/docs

## Authentication

Use the /login endpoint to generate a JWT token.

Example credentials:
username: admin  
password: 123456

Use the token in the Authorization header:

Bearer <your_token>

## Main Endpoints

POST /login  
GET /analyze?url=  
GET /history  
GET /search?url=  
GET /dashboard  

## Logging

All system activity is logged in app.log, including authentication attempts and analysis requests.

## Future Improvements

- Frontend dashboard (React or similar)
- Real vulnerability scanning integration
- Machine learning for anomaly detection
- Deployment in cloud environment

## License

This project is for educational and demonstration purposes.
