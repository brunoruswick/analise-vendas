"""
Análise de Vendas - Loja de Papelaria
Script que lê dados de vendas, calcula métricas e gera gráficos.
"""

import pandas as pd
import matplotlib.pyplot as plt


def carregar_dados(caminho="vendas.csv"):
    df = pd.read_csv(caminho, parse_dates=["data"])
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    return df


def resumo_geral(df):
    print("=" * 40)
    print("RESUMO GERAL DE VENDAS")
    print("=" * 40)
    print(f"Período analisado: {df['data'].min().date()} até {df['data'].max().date()}")
    print(f"Total de itens vendidos: {df['quantidade'].sum()}")
    print(f"Receita total: R$ {df['receita'].sum():,.2f}")
    print(f"Ticket médio por venda: R$ {df['receita'].mean():,.2f}")
    print()


def produto_mais_vendido(df):
    vendas_por_produto = df.groupby("produto")["quantidade"].sum().sort_values(ascending=False)
    print("PRODUTOS MAIS VENDIDOS (em quantidade)")
    print(vendas_por_produto)
    print()
    return vendas_por_produto


def receita_por_categoria(df):
    receita_categoria = df.groupby("categoria")["receita"].sum().sort_values(ascending=False)
    print("RECEITA POR CATEGORIA")
    print(receita_categoria.apply(lambda x: f"R$ {x:,.2f}"))
    print()
    return receita_categoria


def vendas_por_mes(df):
    df_mensal = df.copy()
    df_mensal["mes"] = df_mensal["data"].dt.to_period("M")
    receita_mensal = df_mensal.groupby("mes")["receita"].sum()
    print("RECEITA POR MÊS")
    print(receita_mensal.apply(lambda x: f"R$ {x:,.2f}"))
    print()
    return receita_mensal


def gerar_graficos(vendas_por_produto, receita_categoria, receita_mensal):
    # Gráfico 1: Produtos mais vendidos (barras)
    plt.figure(figsize=(8, 5))
    vendas_por_produto.plot(kind="bar", color="#4C72B0")
    plt.title("Quantidade Vendida por Produto")
    plt.xlabel("Produto")
    plt.ylabel("Unidades vendidas")
    plt.tight_layout()
    plt.savefig("grafico_produtos.png")
    plt.close()

    # Gráfico 2: Receita por categoria (pizza)
    plt.figure(figsize=(6, 6))
    receita_categoria.plot(kind="pie", autopct="%1.1f%%", startangle=90)
    plt.title("Receita por Categoria")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("grafico_categorias.png")
    plt.close()

    # Gráfico 3: Evolução mensal (linha)
    plt.figure(figsize=(8, 5))
    receita_mensal.plot(kind="line", marker="o", color="#55A868")
    plt.title("Evolução da Receita Mensal")
    plt.xlabel("Mês")
    plt.ylabel("Receita (R$)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("grafico_evolucao_mensal.png")
    plt.close()

    print("Gráficos salvos: grafico_produtos.png, grafico_categorias.png, grafico_evolucao_mensal.png")


def main():
    df = carregar_dados()
    resumo_geral(df)
    vendas_por_produto = produto_mais_vendido(df)
    receita_categoria = receita_por_categoria(df)
    receita_mensal = vendas_por_mes(df)
    gerar_graficos(vendas_por_produto, receita_categoria, receita_mensal)


if __name__ == "__main__":
    main()
