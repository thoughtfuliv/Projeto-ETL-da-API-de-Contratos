# Processo de ETL de Contratos do Estado do Ceará

Este projeto visa realizar o processo de ETL, extração, transformação e carga, dos dados referentes a API de Contratos do Estado do Ceará. 
Com base na Arquitetura de Medalhão, é criado no Data Warehouse a camada de raw, contendo os dados brutos obtido da API e a camada de trusted, contendo as tabelas fato e dimensão, obedecendo a modelagem Star Schema. 
Os dados das tabelas finais são carregados no Power BI, oferecendo insights visuais para análise dos contratos.

## Tecnologias
- Python
- PostgreSQL
- Docker
- Power BI

## Arquitetura do Projeto

![alt text](Arquitetura do Projeto.png)

Dados extraídos para o PostgreSQL:
![alt text](PostgreSQL.png)

## Autor
Lívia Christine Soares Pinheiro.
Turma 03 de Engenharia de Dados da Unifor.
Linkedin: https://www.linkedin.com/in/l%C3%ADvia-pinheiro-dados/