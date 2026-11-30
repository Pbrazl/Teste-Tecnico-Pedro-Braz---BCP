MENSAGENS = {
    "NAO_ENCONTRADO": "gestor não localizado na base da CVM",
    "SEM_CUSTODIANTE": "gestor localizado, mas sem custodiante vinculado",
}


def visualizar_resultados(resultados: list[dict]) -> None:
    for r in resultados:
        print("=" * 80)
        print(f"CONSULTA: {r['consulta']}")
        print("=" * 80)

        if r["detalhe"] is None:
            print(f"  {MENSAGENS[r['status']]}\n")
            continue

        for gestor, tabela in r["detalhe"].groupby("GESTOR"):
            print(f"\n{gestor}")
            print(f"  Custodiantes distintos: {tabela['QTD_CUSTODIANTES'].iloc[0]}"
                  f"  (com fundos ativos: {tabela['QTD_CUSTODIANTES_ATIVOS'].iloc[0]})")
            print(f"  Total de fundos:        {tabela['TOTAL_FUNDOS_GESTOR'].iloc[0]}"
                  f"  (ativos: {tabela['TOTAL_FUNDOS_ATIVOS_GESTOR'].iloc[0]})")
            print()
            colunas = ["CUSTODIANTE", "QTD_FUNDOS", "QTD_FUNDOS_ATIVOS"]
            ordenada = tabela[colunas].sort_values("QTD_FUNDOS", ascending=False)
            print(ordenada.to_string(index=False))

        for aviso in r["avisos"]:
            print(f"  [aviso] {aviso}")
        print()

    excecoes = [r for r in resultados if r["detalhe"] is None or r["avisos"]]
    print("=" * 80)
    print("EXCEÇÕES")
    print("=" * 80)
    if not excecoes:
        print("Nenhuma.")
    for r in excecoes:
        motivo = MENSAGENS.get(r["status"]) or "; ".join(r["avisos"])
        print(f'- "{r["consulta"]}": {motivo}')