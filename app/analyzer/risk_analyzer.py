def analyze_risk(data: dict) -> dict:
    risk_score = 0
    findings = []

    # Falha na requisição
    if data.get("status") == "fail":
        risk_score += 60
        findings.append("Falha na coleta de dados")

    # Nenhum conteúdo encontrado
    if data.get("total_titles", 0) == 0:
        risk_score += 30
        findings.append("Nenhum conteúdo relevante encontrado")

    # Pouco conteúdo (site estranho/suspeito)
    if 0 < data.get("total_titles", 0) < 3:
        risk_score += 10
        findings.append("Baixa quantidade de conteúdo")

    return {
        "url": data.get("url"),
        "risk_score": risk_score,
        "risk_level": get_risk_level(risk_score),
        "findings": findings
    }


def get_risk_level(score: int) -> str:
    if score >= 70:
        return "HIGH"
    elif score >= 30:
        return "MEDIUM"
    return "LOW"