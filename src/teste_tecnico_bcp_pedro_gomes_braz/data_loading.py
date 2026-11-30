import pandas as pd
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"

COLUNAS = {
    "cad_fi_hist_gestor.csv": {"CNPJ_FUNDO", "GESTOR", "DT_FIM_GESTOR"},
    "cad_fi_hist_custodiante.csv": {"CNPJ_FUNDO", "CUSTODIANTE", "DT_FIM_CUSTODIANTE"},
}

def csv_to_df(arquivo: str) -> pd.DataFrame:

    df = pd.read_csv( 
        RAW_DIR / arquivo,
        sep=";",
        encoding="latin-1",
        dtype=str)
    
    faltando = COLUNAS[arquivo] - set(df.columns)
    if faltando:
        raise ValueError(f"Colunas ausentes em {arquivo}: {sorted(faltando)}")
    if df.empty:
        raise ValueError(f"Arquivo sem registros: {arquivo}")

    return df


def dataf_custodiante() -> pd.DataFrame:
    return csv_to_df("cad_fi_hist_custodiante.csv")


def dataf_gestor() -> pd.DataFrame:
    return csv_to_df("cad_fi_hist_gestor.csv")
