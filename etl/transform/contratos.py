import psycopg2


def executar():

    conn = psycopg2.connect(
        host="postgres",
        database="dw_ceara_transparente",
        user="admin",
        password="admin123",
        port="5432"
    )

    cursor = conn.cursor()

    sql = """

    CREATE SCHEMA IF NOT EXISTS trusted;

    DROP TABLE IF EXISTS trusted.dim_modalidade;

    CREATE TABLE trusted.dim_modalidade AS
    SELECT DISTINCT
        isn_modalidade AS id,
        descricao_modalidade,
        descricao_tipo,
        descriaco_edital
    FROM raw.contratos;


    DROP TABLE IF EXISTS trusted.dim_credor;

    CREATE TABLE trusted.dim_credor AS
    SELECT DISTINCT
        isn_parte_destino AS id,
        descricao_nome_credor
    FROM raw.contratos;


    DROP TABLE IF EXISTS trusted.dim_financiador;

    CREATE TABLE trusted.dim_financiador AS
    SELECT DISTINCT
        cod_financiador AS id,
        cpf_cnpj_financiador
    FROM raw.contratos;


    DROP TABLE IF EXISTS trusted.dim_tipo_objeto;

    CREATE TABLE trusted.dim_tipo_objeto AS
    SELECT DISTINCT
        flg_tipo AS id,
        tipo_objeto,
        descricao_objeto,
        descricao_tipo
    FROM raw.contratos;


    DROP TABLE IF EXISTS trusted.fato_contratos;

    CREATE TABLE trusted.fato_contratos AS
    SELECT
        id,
        cod_concedente AS id_concedente,
        cod_financiador AS id_financiador,
        cod_gestora AS id_gestora,
        cod_orgao AS id_orgao,
        cod_secretaria AS id_secretaria,
        data_assinatura AS dt_assinatura,
        data_processamento AS dt_processamento,
        data_termino AS dt_termino,
        flg_tipo AS id_tipo,
        isn_parte_destino AS id_credor,
        isn_parte_origem AS id_financiador_origem,
        isn_modalidade AS id_modalidade,
        isn_entidade AS id_entidade,
        num_spu_licitacao AS nu_licitacao,
        valor_can_rstpg AS vl_contrato,
        data_publicacao_portal AS dt_publicacao_portal,
        num_certidao AS nu_certidao,
        num_contrato AS nu_contrato,
        valor_original_concedente AS vl_original_concedente,
        valor_original_contrapartida AS vl_original_contrapartida,
        valor_atualizado_concedente AS vl_atualizado_concedente,
        valor_atualizado_contrapartida AS vl_atualizado_contrapartida,
        created_at AS dt_criacao,
        updated_at AS dt_atualizacao,
        calculated_valor_aditivo AS vl_aditivo,
        calculated_valor_ajuste AS vl_ajuste,
        calculated_valor_empenhado AS vl_empenhado,
        calculated_valor_pago AS vl_pago,
        data_publicacao_doe AS dt_publicacao_doe,
        data_auditoria AS dt_auditoria,
        data_termino_original AS dt_termino_original,
        data_inicio AS dt_inicio,
        data_rescisao AS dt_rescisao
    FROM raw.contratos;

    """

    cursor.execute(sql)

    conn.commit()

    cursor.close()
    conn.close()

    print("Camada trusted criada com sucesso!")