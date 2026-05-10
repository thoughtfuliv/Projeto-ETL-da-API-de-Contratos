import requests
import time

def extrair_api_paginada(base_url, params_base):

    todos_dados = []
    pagina = 1

    while True:

        params = {
            **params_base,
            "page": str(pagina)
        }

        print(f"Consultando página {pagina}...")

        try:

            response = requests.get(
                base_url,
                params=params,
                headers={"accept": "application/json"},
                timeout=60
            )

            response.raise_for_status()

            dados = response.json()

            if not dados:
                break

            if isinstance(dados, dict) and "data" in dados:
                registros = dados["data"]
            else:
                registros = dados

            if len(registros) == 0:
                break

            print(f"Registros encontrados: {len(registros)}")

            todos_dados.extend(registros)

            pagina += 1

            time.sleep(1)

        except Exception as e:
            print(f"Erro: {e}")
            break

    return todos_dados