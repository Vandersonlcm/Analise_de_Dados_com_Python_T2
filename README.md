# 🧠 Projeto Avaliativo – Análise de Dados com Python  
### Curso: **Análise de Dados com Python – Turma 2**  
### Programa: **SCTech – Governo de Santa Catarina**
### Autor: **Vanderson Luiz Cardoso Martins**

---

## 📘 Sobre o Projeto

Este projeto faz parte do **teste avaliativo final** do curso **Análise de Dados com Python – Turma 2**, oferecido pelo programa **SCTech**.  
O objetivo é demonstrar, na prática, o uso das principais **técnicas de linguagem Python** aplicadas à análise de dados, integrando **ETL (Extração, Transformação e Carga)** com **MySQL** e **visualização de resultados**.

O sistema realiza o processamento completo dos dados de viagens oficiais, pagamentos, passagens e trechos, organizando-os em camadas de dados (**Raw**, **Silver** e **Gold**) e gerando análises automatizadas.

---

## 🧩 Estrutura do Projeto

Projeto_Analise_Dados_Python/
│
├── data/
│   ├── 2025_Viagem.csv
│   ├── 2025_Pagamento.csv
│   ├── 2025_Passagem.csv
│   ├── 2025_Trecho.csv
│
├── 0_criar_banco.sql
├── 1_extrair.py
├── 2_transformar.py
├── 3_analise.ipynb
├── banco.py
├── config.py
├── README.md
└── requirements.txt

---

## ⚙️ Tecnologias Utilizadas

| Categoria | Ferramenta / Biblioteca |
|------------|------------------------|
| Linguagem | **Python 3.11+** |
| Banco de Dados | **MySQL 8.0+** |
| Bibliotecas Principais | `pandas`, `mysql.connector`, `matplotlib`, `seaborn` |
| Ambiente | **VS Code** ou **Jupyter Notebook** |
| Sistema Operacional | Windows 10 ou superior |

---

## 🧠 Técnicas de Linguagem Demonstradas

- **Manipulação de dados com Pandas**  
  - Leitura, limpeza e transformação de DataFrames.  
  - Conversão de tipos (`to_datetime`, `to_numeric`).  
  - Cálculo de métricas derivadas (ex: duração e custo total da viagem).

- **Integração com MySQL**  
  - Conexão via `mysql.connector`.  
  - Criação e truncamento de tabelas.  
  - Inserção em lote com placeholders (`%s`).  
  - Criação automática das camadas **Silver** e **Gold**.

- **Tratamento de erros e robustez**  
  - Uso de `errors="ignore"` para evitar falhas em colunas inexistentes.  
  - Substituição de valores nulos (`NaN → None`).  
  - Estrutura modular com funções reutilizáveis.

- **Visualização de dados**  
  - Gráficos de barras e contagem com `matplotlib` e `seaborn`.  
  - Análises descritivas e comparativas no notebook `3_analise.ipynb`.

---

## 🧮 Camadas de Dados

| Camada | Descrição | Origem |
|--------|------------|--------|
| **Raw** | Dados brutos importados dos arquivos CSV. | Pasta `data/` |
| **Silver** | Dados tratados e padronizados. | Criados via `2_transformar.py` |
| **Gold** | Dados consolidados para análise. | Criados automaticamente após transformação |

---

## 🚀 Como Executar o Projeto

### 1️⃣ Instalar dependências
No terminal, dentro da pasta do projeto:

```bash
pip install -r requirements.txt

