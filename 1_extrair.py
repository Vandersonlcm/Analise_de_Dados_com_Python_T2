"""
1_extrair.py
------------
Extrai os CSVs do arquivo viagens_2025_6meses.zip (já presente em data/)
e carrega nas tabelas RAW do MySQL.
"""

import csv
from pathlib import Path
from config import PASTA_DADOS, ARQUIVOS, CSV_SEPARADOR, CSV_ENCODING, TAMANHO_BLOCO
from banco import conectar, executar, inserir_em_lote

# Mapeamento fixo: CSV -> colunas da tabela RAW
MAPEAMENTO_COLUNAS = {
    "2025_Viagem.csv": [
        "Identificador_do_processo_de_viagem", "Numero_da_Proposta_PCDP", "Situacao",
        "Viagem_Urgente", "Justificativa_Urgencia_Viagem", "Codigo_do_orgao_superior",
        "Nome_do_orgao_superior", "Codigo_orgao_solicitante", "Nome_orgao_solicitante",
        "CPF_viajante", "Nome", "Cargo", "Funcao", "Descricao_Funcao",
        "Periodo_Data_de_inicio", "Periodo_Data_de_fim", "Destinos", "Motivo",
        "Valor_diarias", "Valor_passagens", "Valor_devolucao", "Valor_outros_gastos"
    ],
    "2025_Pagamento.csv": [
        "Identificador_do_processo_de_viagem", "Numero_da_Proposta_PCDP",
        "Codigo_do_orgao_superior", "Nome_do_orgao_superior",
        "Codigo_do_orgao_pagador", "Nome_do_orgao_pagador",
        "Codigo_da_unidade_gestora_pagadora", "Nome_da_unidade_gestora_pagadora",
        "Tipo_de_pagamento", "Valor"
    ],
    "2025_Passagem.csv": [
        "Identificador_do_processo_de_viagem", "Numero_da_Proposta_PCDP", "Meio_de_transporte",
        "Pais_Origem_ida", "UF_Origem_ida", "Cidade_Origem_ida",
        "Pais_Destino_ida", "UF_Destino_ida", "Cidade_Destino_ida",
        "Pais_Origem_volta", "UF_Origem_volta", "Cidade_Origem_volta",
        "Pais_Destino_volta", "UF_Destino_volta", "Cidade_Destino_volta",
        "Valor_da_passagem", "Taxa_de_servico", "Data_da_emissao_compra", "Hora_da_emissao_compra"
    ],
    "2025_Trecho.csv": [
        "Identificador_do_processo_de_viagem", "Numero_da_Proposta_PCDP", "Sequencia_Trecho",
        "Origem_Data", "Origem_Pais", "Origem_UF", "Origem_Cidade",
        "Destino_Data", "Destino_Pais", "Destino_UF", "Destino_Cidade",
        "Meio_de_transporte", "Numero_Diarias", "Missao"
    ]
}

def carregar_csv_para_raw(conexao, arquivo_csv, tabela_raw):
    caminho_csv = PASTA_DADOS / arquivo_csv
    with open(caminho_csv, encoding=CSV_ENCODING) as f:
        leitor = csv.reader(f, delimiter=CSV_SEPARADOR)
        next(leitor)
        executar(conexao, f"TRUNCATE TABLE {tabela_raw}")
        colunas = ", ".join([f"`{c}`" for c in MAPEAMENTO_COLUNAS[arquivo_csv]])
        placeholders = ", ".join(["%s"] * len(MAPEAMENTO_COLUNAS[arquivo_csv]))
        sql_insert = f"INSERT INTO {tabela_raw} ({colunas}) VALUES ({placeholders})"
        bloco = []
        for linha in leitor:
            bloco.append(tuple(linha))
            if len(bloco) >= TAMANHO_BLOCO:
                inserir_em_lote(conexao, sql_insert, bloco)
                bloco = []
        if bloco:
            inserir_em_lote(conexao, sql_insert, bloco)
    print(f"✅ {arquivo_csv} carregado em {tabela_raw}")

def main():
    conexao = conectar()
    for chave, info in ARQUIVOS.items():
        carregar_csv_para_raw(conexao, info["csv"], info["tabela_raw"])
    conexao.close()
    print("🎉 Carga concluída com sucesso!")

if __name__ == "__main__":
    main()
