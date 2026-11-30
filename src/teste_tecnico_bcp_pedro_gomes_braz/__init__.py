import sys


def main() -> int:
    from teste_tecnico_bcp_pedro_gomes_braz.data_scrapping import preparar_dados
    from teste_tecnico_bcp_pedro_gomes_braz.cross import consultar, normalizar_entrada
    from teste_tecnico_bcp_pedro_gomes_braz.view import visualizar_resultados
    from teste_tecnico_bcp_pedro_gomes_braz.view_excel import salvar_excel

    nomes = sys.argv[1:]

    if not nomes:
        nomes = input("Informe o(s) gestor(es), separados por vírgula: ").split(",")

    try:
        nomes = normalizar_entrada(nomes)
        print("Baixando dados da CVM...")
        preparar_dados()
        print("Processando...\n")
        resultados = consultar(nomes)
    except ConnectionError as e:
        print(f"[erro] Falha de conexão/download: {e}")
        return 1
    except FileNotFoundError as e:
        print(f"[erro] Arquivo ausente: {e}")
        return 1
    except ValueError as e:
        print(f"[erro] {e}")
        return 2
    except KeyboardInterrupt:
        print("\n[erro] Execução interrompida pelo usuário.")
        return 130

    visualizar_resultados(resultados)

    try:
        caminho = salvar_excel(resultados)
        print(f"\nResultado salvo em: {caminho}")
    except OSError as e:
        print(f"\n[aviso] Não foi possível salvar o Excel: {e}")

    return 0