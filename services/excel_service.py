import pandas as pd
import os


# ==========================================
# CAMINHO EXCEL
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

CAMINHO_EXCEL = os.path.join(
    BASE_DIR,
    'data',
    'arquivos_excel',
    'BASE.xlsx'
)


# ==========================================
# CARREGAR EXCEL
# ==========================================

def carregar_dataframe():

    df = pd.read_excel(
        CAMINHO_EXCEL,
        dtype=str
    )

    df = df.fillna('')

    return df


# ==========================================
# CARREGAR ROTAS
# ==========================================

def carregar_rotas():

    df = carregar_dataframe()

    rotas = (
        df['ROTA']
        .dropna()
        .astype(str)
        .str.strip()
        .unique()
        .tolist()
    )

    # Ordenação numérica crescente

    rotas = sorted(
        rotas,
        key=lambda x: int(x)
        if x.isdigit()
        else x
    )

    return rotas


# ==========================================
# FILTRAR DADOS
# ==========================================

def filtrar_dados(
        rota='',
        cidade='',
        pesquisa=''
):

    df = carregar_dataframe()

    # ======================================
    # FILTRO ROTA
    # ======================================

    if rota:

        df = df[
            df['ROTA'].astype(str) == str(rota)
        ]

    # ======================================
    # FILTRO CIDADE
    # ======================================

    if cidade:

        df = df[
            df['MUNICIPIO'].astype(str) == str(cidade)
        ]

    # ======================================
    # FILTRO PESQUISA
    # ======================================

    if pesquisa:

        pesquisa = pesquisa.lower()

        df = df[

            df.apply(

                lambda row:

                pesquisa in str(
                    row['DESTINATARIO']
                ).lower()

                or

                pesquisa in str(
                    row['ENDERECO']
                ).lower(),

                axis=1

            )

        ]

    # ======================================
    # CIDADES
    # ======================================

    cidades = sorted(

        df['MUNICIPIO']
        .dropna()
        .astype(str)
        .unique()

    )

    # ======================================
    # TABELA
    # ======================================

    tabela = []

    for _, row in df.iterrows():

        tabela.append({

            'se_origem':
                row['SE'],

            'unidade_origem':
                row['CENTRALIZADORA'],

            'rota':
                row['ROTA'],

            'localizacao':
                row['LOCALIZAÇÃO'],

            'cidade':
                row['MUNICIPIO'],

            'destinatario':
                row['DESTINATARIO'],

            'endereco':
                row['ENDERECO'],

            'cep':
                row['CEP']

        })

    return {

        'cidades': cidades,

        'tabela': tabela

    }