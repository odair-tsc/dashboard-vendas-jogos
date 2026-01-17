import os 
import pandas as pd 


CAMINHO_ENTRADA = 'data/raw/pacotes_envio_raw.csv'
CAMINHO_SAIDA = 'data/processed/pacotes_envio_processed.csv'
CAMINHO_DASHBOARD = 'data/analytics/pacotes_envio_dashboard.csv'
    

# Funções de transformação de dados

def remover_linhas_invalidas(df):
    print("\nRemovendo linhas vazias e inválidas...")

    # Remove linhas totalmente vazias
    df = df.dropna(how="all")

    df = df[~df.astype(str).apply(
        lambda linha: linha.str.contains(r"\-{3,}").all(),
        axis=1
    )]

    return df


# Função para dividir a coluna 'Game' em 'Game' e 'platform'
def dividir_coluna_nome_game(df):
    print("\nDividindo coluna 'Game'...")

    if "Game" in df.columns:
        df[["Game", "platform"]] = df["Game"].str.rsplit(" - ",n=1, expand=True)

    return df

# Função para padronizar os valores da coluna 'Region'
def padronizar_regiao(df):
    print("\nPadronizando regiões...")

    mapa = {
        "JP": "Japanese",
        "EN": "English",
        "PT": "Portuguese"
    }

    if "Region" in df.columns:
        df["Region"] = (
            df["Region"]
            .replace(mapa)
        )
    return df

# Função para padronizar os valores da coluna 'Preço Unit Price'
def padronizar_preco(df):
    print("\nPadronizando preços...")

    if "Preço Unit Price" in df.columns:
        df["Preço Unit Price"] = (
            df["Preço Unit Price"]
            .astype(str)
            .str.replace("$", "", regex=False)
            .str.strip()
        )
        
        df["Preço Unit Price"] = pd.to_numeric(df["Preço Unit Price"], errors="coerce")
        
    return df


# Funções de carregamento e salvamento de dados
def carregar_dados():  
    print(f"\nCarregando dados...")
    return pd.read_csv(CAMINHO_ENTRADA , sep =';')


def salvar_dados(df):  
    print(f"\nSalvando dados transformados...")
    df.to_csv(CAMINHO_SAIDA, index=False)


# Função para preparar dados para dashboard
def preparar_dados_dashboard(df):
    print("\nPreparando dados para dashboard...")

    df_dashboard = df.copy()

    df_dashboard["Stock Quantity"] = pd.to_numeric(df["Stock Quantity"], errors="coerce")

    # Criar coluna de faturamento estimado
    df_dashboard["Total Value"] = (
        df_dashboard["Stock Quantity"] * df_dashboard["Preço Unit Price"]
    ).round(3)

    # Selecionar apenas colunas úteis
    df_dashboard = df_dashboard[
        [
            "Game",
            "platform",
            "Send Date",
            "Region",
            "Order Status",
            "E-commerce",
            "Stock Quantity",
            "Preço Unit Price",
            "Total Value",
            "Publisher",
            "Age Rating"
        ]
    ]

    return df_dashboard


def main():

    df = carregar_dados()
    df = remover_linhas_invalidas(df)
    df = dividir_coluna_nome_game(df)
    df = padronizar_regiao(df)
    df = padronizar_preco(df)

    salvar_dados(df)

    df_dashboard = preparar_dados_dashboard(df)
    df_dashboard.to_csv(CAMINHO_DASHBOARD, index=False)

    print("\nETL finalizado com sucesso!")
    print(f"\nColunas Finais Dados Processados: {df.columns}")
    print(f"\nColunas Finais Dados Dashboard: {df_dashboard.columns}")

if __name__ == "__main__":
    main()