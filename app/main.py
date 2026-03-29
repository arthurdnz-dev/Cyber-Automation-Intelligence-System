from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.collector.scraper import collect_data
from app.analyzer.risk_analyzer import analyze_risk
from app.database.db import create_table, save_analysis, get_all_analysis

from app.auth.security import create_access_token, verify_token
from app.auth.user import authenticate_user
from app.utils.logger import logger

app = FastAPI(title="Cyber Intelligence System")

security = HTTPBearer()

create_table()


# DEPENDÊNCIA DE AUTENTICAÇÃO
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = verify_token(token)

    if payload is None:
        raise HTTPException(status_code=401, detail="Token inválido")

    return payload


@app.get("/")
def home():
    return {"message": "API Running"}


# LOGIN
@app.post("/login")
def login(username: str, password: str):
    user = authenticate_user(username, password)
    logger.info(f"Tentativa de login: {username}")

    if not user:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_access_token({"sub": username})
    return {"access_token": token}


# ANALISAR (PROTEGIDO)
@app.get("/analyze")
def analyze(url: str, user=Depends(get_current_user)):
    logger.info(f"Usuário {user['sub']} analisando URL: {url}")
    data = collect_data(url)
    analysis = analyze_risk(data)
    save_analysis(analysis)
    return analysis


# HISTÓRICO (PROTEGIDO)
@app.get("/history")
def history(user=Depends(get_current_user)):
    return get_all_analysis()

@app.get("/dashboard")
def dashboard(user=Depends(get_current_user)):
    data = get_all_analysis()

    total = len(data)
    high = sum(1 for d in data if d[3] == "HIGH")
    medium = sum(1 for d in data if d[3] == "MEDIUM")
    low = sum(1 for d in data if d[3] == "LOW")

    return {
        "total_analysis": total,
        "risk_distribution": {
        "HIGH": high,
        "MEDIUM": medium,
        "LOW": low
        }
    }