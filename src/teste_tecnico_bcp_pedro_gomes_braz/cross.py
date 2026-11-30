from teste_tecnico_bcp_pedro_gomes_braz.data_loading import dataf_custodiante, dataf_gestor
import pandas as pd
import unicodedata

def sem_acento(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto)
    return texto.encode("ascii", "ignore").decode("ascii").upper().strip()

def analisar_gestor(nome: str, gestor: pd.DataFrame, custodiante: pd.DataFrame) -> dict:
    resultado = {"consulta": nome, "status": "OK", "detalhe": None, "avisos": []}
    encontrados = gestor[gestor["GESTOR_NORM"].str.contains(sem_acento(nome), regex=False)]

    if encontrados.empty:
        resultado["status"] = "NAO_ENCONTRADO"
        return resultado

    nomes = encontrados["GESTOR"].unique()
    if len(nomes) > 1:
        resultado["avisos"].append(f"Termo corresponde a {len(nomes)} gestores: {', '.join(nomes)}")

    df = encontrados.merge(custodiante.dropna(subset=["CUSTODIANTE"]), on="CNPJ_FUNDO", how="inner")

    if df.empty:
        resultado["status"] = "SEM_CUSTODIANTE"
        return resultado

    df["ATIVO"] = df["DT_FIM_GESTOR"].isna() & df["DT_FIM_CUSTODIANTE"].isna()
    df["FUNDO_ATIVO"] = df["CNPJ_FUNDO"].where(df["ATIVO"])

    detalhe = (
        df.groupby(["GESTOR", "CUSTODIANTE"])
        .agg(QTD_FUNDOS=("CNPJ_FUNDO", "nunique"), QTD_FUNDOS_ATIVOS=("FUNDO_ATIVO", "nunique"))
        .reset_index()
    )

    detalhe["QTD_CUSTODIANTES"] = detalhe.groupby("GESTOR")["CUSTODIANTE"].transform("nunique")
    detalhe["TOTAL_FUNDOS_GESTOR"] = detalhe["GESTOR"].map(df.groupby("GESTOR")["CNPJ_FUNDO"].nunique())
    detalhe["TOTAL_FUNDOS_ATIVOS_GESTOR"] = detalhe["GESTOR"].map(df.groupby("GESTOR")["FUNDO_ATIVO"].nunique())
    detalhe["QTD_CUSTODIANTES_ATIVOS"] = (
        detalhe["GESTOR"]
        .map(df[df["ATIVO"]].groupby("GESTOR")["CUSTODIANTE"].nunique())
        .fillna(0)
        .astype(int)
    )

    resultado["detalhe"] = detalhe
    return resultado


def normalizar_entrada(nomes: str | list[str]) -> list[str]:
    if isinstance(nomes, str):
        nomes = [nomes]
        
    partes = []
    for n in nomes:
        if n:
            partes.extend(n.split(","))
    nomes = [p.strip().strip("[]\"'").strip() for p in partes]
    nomes = list(dict.fromkeys(n for n in nomes if n))

    if not nomes:
        raise ValueError("Entrada vazia: informe ao menos um gestor.")
    return nomes

def consultar(nomes: str | list[str]) -> list[dict]:
    nomes = normalizar_entrada(nomes)

    gestor = dataf_gestor()
    custodiante = dataf_custodiante()
    gestor["GESTOR_NORM"] = gestor["GESTOR"].fillna("").map(sem_acento)

    return [analisar_gestor(n, gestor, custodiante) for n in nomes]