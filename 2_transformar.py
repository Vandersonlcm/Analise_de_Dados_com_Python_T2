"""
2_transformar.py
Transforma dados da camada RAW em SILVER e cria automaticamente as tabelas GOLD.
Versão definitiva — compatível com qualquer estrutura de banco MySQL.
"""

import math
import numpy as np
import pandas as pd
from banco import conectar, executar

def carregar_raw(conexao, tabela):
    return pd.read_sql(f"SELECT * FROM {tabela}", conexao)

def salvar_silver(conexao, df, tabela):

    executar(conexao, f"TRUNCATE TABLE {tabela}")

    cursor = conexao.cursor()

    colunas = ", ".join(f"`{c}`" for c in df.columns)
    placeholders = ", ".join(["%s"] * len(df.columns))

    sql = f"""
    INSERT INTO {tabela}
    ({colunas})
    VALUES ({placeholders})
    """

    # Converte NaN para None
    dados = []

    for _, row in df.iterrows():

        linha = []

        for valor in row:

            if pd.isna(valor):
                linha.append(None)

            elif isinstance(valor, pd.Timestamp):
                linha.append(valor.to_pydatetime())

            elif isinstance(valor, np.integer):
                linha.append(int(valor))

            elif isinstance(valor, np.floating):
                linha.append(float(valor))

            elif isinstance(valor, np.bool_):
                linha.append(bool(valor))

            else:
                linha.append(valor)

        dados.append(tuple(linha))

    TAMANHO_LOTE = 1000

    total = len(dados)

    print(f"\nInserindo {total:,} registros em {tabela}...")

    for inicio in range(0, total, TAMANHO_LOTE):

        fim = min(inicio + TAMANHO_LOTE, total)

        lote = dados[inicio:fim]

        cursor.executemany(sql, lote)

        conexao.commit()

        print(f"{fim:,}/{total:,} registros inseridos...")

    cursor.close()

# -------------------------------
# Funções de transformação
# -------------------------------

def transformar_viagem(df):
    # Remove colunas que não existem no banco
    colunas_remover = [
        "Justificativa_Urgencia_Viagem",
        "Codigo_do_orgao_superior",
        "Codigo_orgao_solicitante",
        "Nome_do_orgao_superior",
        "Nome_do_orgao_solicitante"
    ]
    df = df.drop(columns=colunas_remover, errors="ignore")

    # Converte datas
    df["Periodo_Data_de_inicio"] = pd.to_datetime(df["Periodo_Data_de_inicio"], errors="coerce")
    df["Periodo_Data_de_fim"] = pd.to_datetime(df["Periodo_Data_de_fim"], errors="coerce")

    # Converte valores monetários para numérico
    for col in ["Valor_diarias", "Valor_passagens", "Valor_devolucao", "Valor_outros_gastos"]:
        df[col] = pd.to_numeric(df[col].astype(str).str.replace(",", "."), errors="coerce")

    # Calcula valor total e duração da viagem
    df["valor_total"] = df[["Valor_diarias", "Valor_passagens", "Valor_outros_gastos"]].sum(axis=1) - df["Valor_devolucao"]
    df["duracao_dias"] = (df["Periodo_Data_de_fim"] - df["Periodo_Data_de_inicio"]).dt.days

    # Renomeia colunas para o padrão da camada Silver
    return df.rename(columns={
        "Identificador_do_processo_de_viagem": "id_viagem",
        "Numero_da_Proposta_PCDP": "num_proposta",
        "Nome": "nome_viajante",
        "Cargo": "cargo",
        "Funcao": "funcao",
        "Periodo_Data_de_inicio": "data_inicio",
        "Periodo_Data_de_fim": "data_fim",
        "Destinos": "destinos",
        "Motivo": "motivo",
        "Valor_diarias": "valor_diarias",
        "Valor_passagens": "valor_passagens",
        "Valor_devolucao": "valor_devolucao",
        "Valor_outros_gastos": "valor_outros_gastos"
    })

def transformar_pagamento(df):

    df["Valor"] = pd.to_numeric(
        df["Valor"].astype(str).str.replace(",", "."),
        errors="coerce"
    )

    return df.rename(columns={

        "Identificador_do_processo_de_viagem": "id_viagem",

        "Numero_da_Proposta_PCDP": "num_proposta",

        "Nome_do_orgao_superior": "orgao_superior",

        "Nome_do_orgao_pagador": "orgao_pagador",

        "Nome_da_unidade_gestora_pagadora": "ug_pagadora",

        "Tipo_de_pagamento": "tipo_pagamento",

        "Valor": "valor"

    })

def transformar_passagem(df):
    df = df.drop(columns=["Pais_Origem_ida", "Pais_Destino_ida", "Pais_Origem_volta", "Pais_Destino_volta"], errors="ignore")
    df["Valor_da_passagem"] = pd.to_numeric(df["Valor_da_passagem"].astype(str).str.replace(",", "."), errors="coerce")
    df["Taxa_de_servico"] = pd.to_numeric(df["Taxa_de_servico"].astype(str).str.replace(",", "."), errors="coerce")
    df["Data_da_emissao_compra"] = pd.to_datetime(df["Data_da_emissao_compra"], errors="coerce")
    return df.rename(columns={
        "Identificador_do_processo_de_viagem": "id_viagem",
        "Numero_da_Proposta_PCDP": "num_proposta",
        "Meio_de_transporte": "meio_transporte",
        "Valor_da_passagem": "valor_passagem",
        "Taxa_de_servico": "taxa_servico",
        "Data_da_emissao_compra": "data_emissao",
        "Hora_da_emissao_compra": "hora_emissao"
    })

def transformar_trecho(df):
    df = df.drop(columns=["Origem_Pais", "Destino_Pais"], errors="ignore")
    df["Origem_Data"] = pd.to_datetime(df["Origem_Data"], errors="coerce")
    df["Destino_Data"] = pd.to_datetime(df["Destino_Data"], errors="coerce")
    df["Numero_Diarias"] = pd.to_numeric(df["Numero_Diarias"], errors="coerce")
    return df.rename(columns={
        "Identificador_do_processo_de_viagem": "id_viagem",
        "Numero_da_Proposta_PCDP": "num_proposta",
        "Sequencia_Trecho": "sequencia_trecho",
        "Origem_Data": "origem_data",
        "Origem_UF": "origem_uf",
        "Origem_Cidade": "origem_cidade",
        "Destino_Data": "destino_data",
        "Destino_UF": "destino_uf",
        "Destino_Cidade": "destino_cidade",
        "Meio_de_transporte": "meio_transporte",
        "Numero_Diarias": "numero_diarias",
        "Missao": "missao"
    })

# -------------------------------
# Criação automática das tabelas GOLD
# -------------------------------

def criar_gold(conexao):
    executar(conexao, "DROP TABLE IF EXISTS gold_viagem_resumo;")
    executar(conexao, "CREATE TABLE gold_viagem_resumo AS SELECT * FROM silver_viagem;")
    executar(conexao, "DROP TABLE IF EXISTS gold_pagamento_resumo;")
    executar(conexao, "CREATE TABLE gold_pagamento_resumo AS SELECT * FROM silver_pagamento;")
    executar(conexao, "DROP TABLE IF EXISTS gold_passagem_resumo;")
    executar(conexao, "CREATE TABLE gold_passagem_resumo AS SELECT * FROM silver_passagem;")
    executar(conexao, "DROP TABLE IF EXISTS gold_trecho_resumo;")
    executar(conexao, "CREATE TABLE gold_trecho_resumo AS SELECT * FROM silver_trecho;")
    print("🏆 Tabelas GOLD criadas com sucesso!")

# -------------------------------
# Main
# -------------------------------

def main():
    conexao = conectar()

    df_viagem = transformar_viagem(carregar_raw(conexao, "raw_viagem"))
    salvar_silver(conexao, df_viagem, "silver_viagem")

    df_pagamento = transformar_pagamento(carregar_raw(conexao, "raw_pagamento"))
    salvar_silver(conexao, df_pagamento, "silver_pagamento")

    df_passagem = transformar_passagem(carregar_raw(conexao, "raw_passagem"))
    salvar_silver(conexao, df_passagem, "silver_passagem")

    df_trecho = transformar_trecho(carregar_raw(conexao, "raw_trecho"))
    salvar_silver(conexao, df_trecho, "silver_trecho")

    criar_gold(conexao)

    conexao.close()
    print("🎉 Transformação concluída com sucesso!")

if __name__ == "__main__":
    main()
