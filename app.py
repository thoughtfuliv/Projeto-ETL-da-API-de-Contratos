from etl.extract.contratos import executar as extrair_contratos
from etl.transform.contratos import executar as transformar_contratos


print("Iniciando extração de dados...")

extrair_contratos()

print("Processo de extração finalizado!")


print("Executando transformação para camada trusted...")

transformar_contratos()

print("Transformação finalizada!")


print("Fim do processo!")