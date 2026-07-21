-- ============================================================
-- SCRIPT 0_criar_banco.sql
-- Criação do banco e das tabelas RAW, SILVER e GOLD
-- ============================================================

DROP DATABASE IF EXISTS transparencia;
CREATE DATABASE transparencia;
USE transparencia;

-- ============================================================
-- TABELAS RAW (cópia fiel dos CSVs, nomes normalizados)
-- ============================================================

CREATE TABLE raw_viagem (
    Identificador_do_processo_de_viagem VARCHAR(50),
    Numero_da_Proposta_PCDP VARCHAR(50),
    Situacao VARCHAR(100),
    Viagem_Urgente VARCHAR(10),
    Justificativa_Urgencia_Viagem VARCHAR(4000),
    Codigo_do_orgao_superior VARCHAR(50),
    Nome_do_orgao_superior VARCHAR(255),
    Codigo_orgao_solicitante VARCHAR(50),
    Nome_orgao_solicitante VARCHAR(255),
    CPF_viajante VARCHAR(20),
    Nome VARCHAR(255),
    Cargo VARCHAR(255),
    Funcao VARCHAR(255),
    Descricao_Funcao VARCHAR(255),
    Periodo_Data_de_inicio VARCHAR(20),
    Periodo_Data_de_fim VARCHAR(20),
    Destinos VARCHAR(4000),
    Motivo VARCHAR(4000),
    Valor_diarias VARCHAR(50),
    Valor_passagens VARCHAR(50),
    Valor_devolucao VARCHAR(50),
    Valor_outros_gastos VARCHAR(50)
);

CREATE TABLE raw_pagamento (
    Identificador_do_processo_de_viagem VARCHAR(50),
    Numero_da_Proposta_PCDP VARCHAR(50),
    Codigo_do_orgao_superior VARCHAR(50),
    Nome_do_orgao_superior VARCHAR(255),
    Codigo_do_orgao_pagador VARCHAR(50),
    Nome_do_orgao_pagador VARCHAR(255),
    Codigo_da_unidade_gestora_pagadora VARCHAR(50),
    Nome_da_unidade_gestora_pagadora VARCHAR(255),
    Tipo_de_pagamento VARCHAR(100),
    Valor VARCHAR(50)
);

CREATE TABLE raw_passagem (
    Identificador_do_processo_de_viagem VARCHAR(50),
    Numero_da_Proposta_PCDP VARCHAR(50),
    Meio_de_transporte VARCHAR(50),
    Pais_Origem_ida VARCHAR(60),
    UF_Origem_ida VARCHAR(40),
    Cidade_Origem_ida VARCHAR(80),
    Pais_Destino_ida VARCHAR(60),
    UF_Destino_ida VARCHAR(40),
    Cidade_Destino_ida VARCHAR(80),
    Pais_Origem_volta VARCHAR(60),
    UF_Origem_volta VARCHAR(40),
    Cidade_Origem_volta VARCHAR(80),
    Pais_Destino_volta VARCHAR(60),
    UF_Destino_volta VARCHAR(40),
    Cidade_Destino_volta VARCHAR(80),
    Valor_da_passagem VARCHAR(50),
    Taxa_de_servico VARCHAR(50),
    Data_da_emissao_compra VARCHAR(20),
    Hora_da_emissao_compra VARCHAR(20)
);

CREATE TABLE raw_trecho (
    Identificador_do_processo_de_viagem VARCHAR(50),
    Numero_da_Proposta_PCDP VARCHAR(50),
    Sequencia_Trecho VARCHAR(10),
    Origem_Data VARCHAR(20),
    Origem_Pais VARCHAR(60),
    Origem_UF VARCHAR(40),
    Origem_Cidade VARCHAR(80),
    Destino_Data VARCHAR(20),
    Destino_Pais VARCHAR(60),
    Destino_UF VARCHAR(40),
    Destino_Cidade VARCHAR(80),
    Meio_de_transporte VARCHAR(50),
    Numero_Diarias VARCHAR(50),
    Missao VARCHAR(255)
);

-- ============================================================
-- TABELAS SILVER (tipadas e padronizadas)
-- ============================================================

CREATE TABLE silver_viagem (
    id_viagem VARCHAR(50),
    num_proposta VARCHAR(50),
    situacao VARCHAR(100),
    viagem_urgente VARCHAR(10),
    justificativa_urgencia VARCHAR(4000),
    cod_orgao_superior VARCHAR(50),
    nome_orgao_superior VARCHAR(255),
    cod_orgao_solicitante VARCHAR(50),
    nome_orgao_solicitante VARCHAR(255),
    cpf_viajante VARCHAR(20),
    nome_viajante VARCHAR(255),
    cargo VARCHAR(255),
    funcao VARCHAR(255),
    descricao_funcao VARCHAR(255),
    data_inicio DATE,
    data_fim DATE,
    destinos VARCHAR(4000),
    motivo VARCHAR(4000),
    valor_diarias DECIMAL(12,2),
    valor_passagens DECIMAL(12,2),
    valor_devolucao DECIMAL(12,2),
    valor_outros_gastos DECIMAL(12,2),
    valor_total DECIMAL(12,2),
    duracao_dias INT
);

CREATE TABLE silver_pagamento (
    id_viagem VARCHAR(50),
    num_proposta VARCHAR(50),
    cod_orgao_superior VARCHAR(50),
    nome_orgao_superior VARCHAR(255),
    cod_orgao_pagador VARCHAR(50),
    nome_orgao_pagador VARCHAR(255),
    cod_ug_pagadora VARCHAR(50),
    nome_ug_pagadora VARCHAR(255),
    tipo_pagamento VARCHAR(100),
    valor DECIMAL(12,2)
);

CREATE TABLE silver_passagem (
    id_viagem VARCHAR(50),
    num_proposta VARCHAR(50),
    meio_transporte VARCHAR(50),
    origem_pais_ida VARCHAR(60),
    origem_uf_ida VARCHAR(40),
    origem_cidade_ida VARCHAR(80),
    destino_pais_ida VARCHAR(60),
    destino_uf_ida VARCHAR(40),
    destino_cidade_ida VARCHAR(80),
    origem_pais_volta VARCHAR(60),
    origem_uf_volta VARCHAR(40),
    origem_cidade_volta VARCHAR(80),
    destino_pais_volta VARCHAR(60),
    destino_uf_volta VARCHAR(40),
    destino_cidade_volta VARCHAR(80),
    valor_passagem DECIMAL(12,2),
    taxa_servico DECIMAL(12,2),
    data_emissao DATE,
    hora_emissao VARCHAR(20)
);

CREATE TABLE silver_trecho (
    id_viagem VARCHAR(50),
    num_proposta VARCHAR(50),
    sequencia_trecho VARCHAR(10),
    origem_data DATE,
    origem_pais VARCHAR(60),
    origem_uf VARCHAR(40),
    origem_cidade VARCHAR(80),
    destino_data DATE,
    destino_pais VARCHAR(60),
    destino_uf VARCHAR(40),
    destino_cidade VARCHAR(80),
    meio_transporte VARCHAR(50),
    numero_diarias INT,
    missao VARCHAR(255)
);

-- ============================================================
-- TABELAS GOLD (resumos e agregações)
-- ============================================================

CREATE TABLE gold_viagem_resumo (
    id_viagem VARCHAR(50),
    num_proposta VARCHAR(50),
    nome_viajante VARCHAR(255),
    cargo VARCHAR(255),
    funcao VARCHAR(255),
    data_inicio DATE,
    data_fim DATE,
    duracao_dias INT,
    destinos VARCHAR(4000),
    motivo VARCHAR(4000),
    valor_total DECIMAL(12,2),
    valor_diarias DECIMAL(12,2),
    valor_passagens DECIMAL(12,2),
    valor_outros_gastos DECIMAL(12,2),
    valor_devolucao DECIMAL(12,2),
    orgao_superior VARCHAR(255),
    orgao_solicitante VARCHAR(255)
);

CREATE TABLE gold_pagamento_resumo (
    id_viagem VARCHAR(50),
    num_proposta VARCHAR(50),
    orgao_superior VARCHAR(255),
    orgao_pagador VARCHAR(255),
    ug_pagadora VARCHAR(255),
    tipo_pagamento VARCHAR(100),
    valor DECIMAL(12,2)
);

CREATE TABLE gold_passagem_resumo (
    id_viagem VARCHAR(50),
    num_proposta VARCHAR(50),
    meio_transporte VARCHAR(50),
    origem VARCHAR(255),
    destino VARCHAR(255),
    valor_passagem DECIMAL(12,2),
    taxa_servico DECIMAL(12,2),
    data_emissao DATE
);

CREATE TABLE gold_trecho_resumo (
    id_viagem VARCHAR(50),
    num_proposta VARCHAR(50),
    sequencia_trecho VARCHAR(10),
    origem VARCHAR(255),
    destino VARCHAR(255),
    meio_transporte VARCHAR(50),
    numero_diarias INT,
    missao VARCHAR(255)
);
