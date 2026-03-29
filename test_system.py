from app.collector.scraper import collect_data
from app.analyzer.risk_analyzer import analyze_risk
from app.database.db import create_table, save_analysis

if __name__ == "__main__":
    url = "https://example.com"

    # Criar tabela (caso não exista)
    create_table()

    data = collect_data(url)
    print("\n[COLETA]")
    print(data)

    analysis = analyze_risk(data)
    print("\n[ANÁLISE DE RISCO]")
    print(analysis)

    # Salvar no banco
    save_analysis(analysis)
    print("\n Dados salvos no banco com sucesso!")