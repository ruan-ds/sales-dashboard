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
## Decisões técnicas

- [ADR-008: Padrões de commit](docs/adr/ADR-008-padrao-commit.md)
- [ADR-010: Regras de escrita para ADRs](docs/adr/ADR-010-regras-de-escrita-para-adrs-do-projeto.md)

## Instalação e execução

Validado com Python 3.12.14. Instale Python 3.12 e execute na raiz do projeto:

```sh
python -m venv .venv
```

Ative o ambiente no PowerShell com `.venv\Scripts\Activate.ps1` ou no Linux/macOS
com `source .venv/bin/activate`. Depois:

```sh
python -m pip install -r requirements
python app.py
```

Abra http://127.0.0.1:8050. O servidor é destinado ao desenvolvimento local.
O modo debug fica desligado por padrão. Para ativá-lo no PowerShell, execute
`$env:DASH_DEBUG="1"` antes de iniciar a aplicação; no Linux/macOS, use
`DASH_DEBUG=1 python app.py`.

## Dados e métricas

O arquivo `sales.csv`, localizado ao lado de `app.py`, deve conter as colunas
`Date`, `Product`, `Quantity`, `Unit Price` e `Total Value`, sem campos vazios.
Datas devem usar `YYYY-MM-DD`; valores numéricos devem ser finitos e não negativos.
A aplicação valida o arquivo na inicialização e deve ser reiniciada após alterações.

Receita é a soma de `Total Value`; quantidade é a soma de `Quantity`.
`Average Ticket` representa a média de `Total Value` por linha, não por pedido
identificado. O símbolo `$` é uma convenção de apresentação; o dataset não informa
a moeda. Linhas repetidas são preservadas, pois não há identificadores de venda
para distinguir duplicações de transações legítimas.

Limpar produto equivale a selecionar todos; datas ausentes usam os limites do
arquivo. Intervalos sem vendas ou invertidos exibem valores zero e uma mensagem.

## Verificação

```sh
python -m unittest discover -s tests -v
```

Os testes verificam filtros, totais, agregação, CSV inválido, execução a partir de
outro diretório e rotas HTTP/callback. Não substituem a revisão visual no navegador.
As versões diretas estão fixadas em `requirements`; dependências transitivas ainda
são resolvidas durante a instalação.
