# 📊 Dashboard de Vendas de Jogos —  Google Sheets

Projeto focado em **limpeza, transformação e análise de dados**, utilizando Python (Pandas) para construir um pipeline de ETL e **Google Sheets para visualização em dashboard interativo**.

---

## 🎯 Objetivo do Projeto

Simular um cenário real de negócio onde uma empresa distribuidora de jogos precisa transformar uma base de dados bruta e desorganizada em informações claras para apoiar decisões estratégicas.

O projeto responde perguntas como:
- Quais plataformas concentram maior volume de envios?
- Quais jogos são mais relevantes para o negócio?
- Como o volume de envios evolui ao longo do tempo?
- Qual a distribuição de envios por região?
- Qual o faturamento estimado da operação?

---

## 🧠 Conceitos aplicados

- ETL (Extract, Transform, Load)
- Limpeza e padronização de dados com Pandas
- Criação de métricas e KPIs
- Tabelas dinâmicas e visualização de dados
- Construção de dashboard no Google Sheets

---

## 🗂 Estrutura do Projeto
```
dashboard-vendas-jogos/
│
├── data/
│ ├── raw/
│ │ └── pacotes_envio_raw.csv
│ ├── processed/
│ │ └── pacotes_envio_processed.csv
│ └── analytics/
│ └── pacotes_envio_dashboard.csv
│
├── dashboard/
│ └── link_dashboard.txt
│
├── src/
│ └── etl_vendas.py
│
├── README.md
├── requirements.txt
└── .gitignore
```
### 📁 data/
- **raw/**: dados brutos fictícios
- **processed/**: dados limpos e transformados
- **analytics/**: dados pronto para criação do dashboard

---

## ⚙️ Tecnologias utilizadas

- Python 3
- Pandas
- Google Sheets (Dashboard)
- Git & GitHub

---

## ▶️ Como executar o projeto

Instale as dependências:

```
pip install -r requirements.txt
```

Execute o pipeline de ETL:

```
python src/etl_vendas.py
```

Ao final da execução, será gerado o arquivo:

```
data/analytics/pacotes_envio_dashboard.csv
```
Esse arquivo é utilizado como base para o dashboard.

---

## 📊 Dashboard

O dashboard foi construído no Google Sheets com foco em clareza visual e suporte à tomada de decisão.


**Elementos presentes:**

- KPIs principais (envios totais, receita estimada, jogos únicos, plataformas ativas)

- Gráfico de envios por plataforma

- Top 10 jogos mais enviados

- Evolução temporal de envios

- Distribuição por região


O link público do dashboard está disponível em:
```
dashboard/link_dashboard.txt
```
---
## 📌 Observações

- Os dados utilizados são fictícios

- Projeto desenvolvido para aprendizado

## License

[MIT](https://choosealicense.com/licenses/mit/)