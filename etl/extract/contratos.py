import pandas as pd
from utils.api import extrair_api_paginada
from config.database import engine

BASE_URL = "https://api-dados-abertos.cearatransparente.ce.gov.br/transparencia/contratos/contratos"

def executar():

    dados = extrair_api_paginada(
        BASE_URL,
        {
            "data_assinatura_inicio": "01/01/2025",
            "data_assinatura_fim": "31/12/2025"
        }
    )

    df = pd.json_normalize(dados)

    print(f"Total contratos: {len(df)}")

    df.to_sql(
        name="contratos",
        con=engine,
        schema="raw",
        if_exists="replace",
        index=False
    )

    print("Base de contratos salva!")