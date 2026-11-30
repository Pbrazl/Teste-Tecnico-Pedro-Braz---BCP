from datetime import datetime
from pathlib import Path
import pandas as pd

OUTPUT_DIR = Path(__file__).resolve().parents[2] / "data" / "output"


def salvar_excel(resultados: list[dict]) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    caminho = OUTPUT_DIR / f"resultado_{datetime.now():%Y%m%d_%H%M%S}.xlsx"

    detalhes = [
        r["detalhe"].assign(CONSULTA=r["consulta"])
        for r in resultados
        if r["detalhe"] is not None
    ]
    excecoes = pd.DataFrame(
        [
            {"CONSULTA": r["consulta"], "STATUS": r["status"], "AVISOS": " | ".join(r["avisos"])}
            for r in resultados
            if r["status"] != "OK" or r["avisos"]
        ],
        columns=["CONSULTA", "STATUS", "AVISOS"],
    )

    with pd.ExcelWriter(caminho) as writer:
        if detalhes:
            pd.concat(detalhes).to_excel(writer, sheet_name="Detalhe", index=False)
        excecoes.to_excel(writer, sheet_name="Excecoes", index=False)

    return caminho