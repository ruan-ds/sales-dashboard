# Sales Dashboard

## Descrição
Ferramenta de visualização e análise de dados de vendas construída com Python. O projeto transforma um dataset CSV em um painel interativo, permitindo explorar métricas de desempenho comercial com filtros dinâmicos e atualização reativa dos gráficos.

---

## Preview
![Visão Geral](assets/dashboard_preview.png)

![Série Temporal](assets/dashboard_time_preview.png)

---

## O que este projeto demonstra
- Manipulação e filtragem de dados com **pandas** (boolean indexing, groupby, agregações)
- Construção de interface reativa com **Dash**, utilizando callbacks para atualizar múltiplos componentes a partir de inputs simultâneos
- Geração de visualizações dinâmicas com **Plotly Express** (gráfico de barras e série temporal)
- Separação entre lógica de dados e camada de apresentação
- Estilização customizada via CSS com tema escuro aplicado tanto ao layout quanto aos gráficos

---

## Funcionalidades
- Filtro por produto (dropdown dinâmico gerado a partir dos dados)
- Filtro por intervalo de datas
- Alternância entre métricas: Receita Total e Quantidade Vendida
- KPIs calculados em tempo real: Receita Total, Quantidade Vendida e Ticket Médio
- Gráfico de barras por produto e gráfico de linha temporal, ambos reativos aos filtros

---

## Tecnologias
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-%233F4F75.svg?style=for-the-badge&logo=plotly&logoColor=white)
![Dash](https://img.shields.io/badge/dash-%23008DE4.svg?style=for-the-badge&logo=plotly&logoColor=white)
![CSS3](https://img.shields.io/badge/css3-%231572B6.svg?style=for-the-badge&logo=css3&logoColor=white)

---

## Estrutura
```
├── app.py          # Aplicação Dash e lógica de callbacks
├── sales.csv       # Dataset de entrada
├── assets/
│   └── custom.css  # Tema escuro customizado
└── requirements    # Dependências do projeto
```