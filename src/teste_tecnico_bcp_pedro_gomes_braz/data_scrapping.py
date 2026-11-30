from pathlib import Path
import zipfile
import requests
import time

URL = "https://dados.cvm.gov.br/dados/FI/CAD/DADOS/cad_fi_hist.zip"
RAW_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"
ARQUIVOS = ["cad_fi_hist_custodiante.csv", "cad_fi_hist_gestor.csv"]
TENTATIVAS = 3
ZIP_PATH = RAW_DIR / "cad_fi_hist.zip"

def baixar_dados() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    tmp = ZIP_PATH.with_suffix(".tmp")
    ultimo_erro = None

    
    for tentativa in range(1, TENTATIVAS + 1):
        try:
            resp = requests.get(URL, timeout=60)
            resp.raise_for_status()
            tmp.write_bytes(resp.content)

            if not zipfile.is_zipfile(tmp):
                raise ValueError("o conteúdo baixado não é um ZIP válido")

            tmp.replace(ZIP_PATH)
            return
        
        except (requests.RequestException, ValueError) as e:
            ultimo_erro = e
            print(f"[aviso] Tentativa {tentativa}/{TENTATIVAS} de download falhou: {e}")
            if tentativa < TENTATIVAS:
                time.sleep(2 ** tentativa)
        finally:
            tmp.unlink(missing_ok=True)

    raise ConnectionError(f"Não foi possível baixar {URL}. Último erro: {ultimo_erro}")


def extrair_csvs() -> None:
    try:
        with zipfile.ZipFile(ZIP_PATH) as z:
            faltando = [a for a in ARQUIVOS if a not in z.namelist()]
            if faltando:
                raise ValueError(f"Arquivos ausentes dentro do ZIP: {faltando}")
            for nome in ARQUIVOS:
                z.extract(nome, RAW_DIR)
    except zipfile.BadZipFile as e:
        raise ValueError(f"ZIP corrompido: {ZIP_PATH}") from e


def preparar_dados() -> None:
    try:
        baixar_dados()
    except ConnectionError as e:
        if ZIP_PATH.exists() and zipfile.is_zipfile(ZIP_PATH):
            print(f"[aviso] {e}")
            print(f"[aviso] Usando cópia local já existente: {ZIP_PATH}")
        else:
            raise
    extrair_csvs()


if __name__ == "__main__":
    preparar_dados()