# 📊 Análise de Vendas - Loja de Papelaria

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-orange)
![Status](https://img.shields.io/badge/status-concluído-success)

Script de análise de dados que processa um histórico de vendas de uma loja de papelaria (dados fictícios), calcula métricas de negócio e gera visualizações gráficas automaticamente.

## 🎯 O que o script faz

- 📈 Calcula receita total, ticket médio e total de itens vendidos
- 🏆 Identifica os produtos mais vendidos
- 🗂️ Agrupa receita por categoria de produto
- 📅 Mostra a evolução da receita mês a mês
- 🖼️ Gera 3 gráficos automaticamente (barras, pizza e linha)

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Pandas** — leitura, agrupamento e cálculo sobre os dados
- **Matplotlib** — geração dos gráficos

## 📂 Estrutura do projeto

```
analise-vendas/
├── analise.py                      # script principal
├── vendas.csv                      # base de dados (fictícia)
├── grafico_produtos.png            # gerado automaticamente
├── grafico_categorias.png          # gerado automaticamente
├── grafico_evolucao_mensal.png     # gerado automaticamente
└── README.md
```

## 🚀 Como executar

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/analise-vendas.git
cd analise-vendas

# Instale as dependências
pip install pandas matplotlib

# Execute a análise
python analise.py
```

O script imprime o resumo no terminal e salva os 3 gráficos como imagens `.png` na mesma pasta.

## 📈 Exemplos de saída

### Quantidade vendida por produto
![Gráfico de produtos](grafico_produtos.png)

### Receita por categoria
![Gráfico de categorias](grafico_categorias.png)

### Evolução mensal da receita
![Evolução mensal](grafico_evolucao_mensal.png)

## 🧠 O que esse projeto demonstra

- Manipulação de dados tabulares com **Pandas** (`groupby`, `sum`, `mean`)
- Criação de colunas calculadas (receita = quantidade × preço)
- Trabalho com datas (`parse_dates`, agrupamento mensal com `Period`)
- Geração de gráficos com **Matplotlib** (barras, pizza, linha)
- Organização de um pipeline de análise de dados ponta a ponta: ler → processar → calcular → visualizar

## 🔮 Possíveis melhorias futuras

- [ ] Receber o nome do arquivo CSV via linha de comando
- [ ] Exportar o resumo para um relatório em PDF
- [ ] Adicionar dashboard interativo com Streamlit
- [ ] Conectar com banco de dados real ao invés de CSV

## 📄 Licença

Este projeto está sob a licença MIT.

---

Desenvolvido como parte dos meus estudos em Python e análise de dados. 🐍
