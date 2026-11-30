## Pré-requisitos

- Python 3.14 ou superior

---

## Dependências

Em `pyproject.toml` e instaladas automaticamente na instalação

---

## Instalação

Abrir o terminal na pasta do projeto

### Opção 1 – pip

```powershell
# 1. Criar o ambiente virtual
python -m venv .venv

# 2. Ativar o ambiente virtual
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# Linux / macOS
source .venv/bin/activate

# 3. Instalar o projeto e as dependências
pip install -e .
```

### Opção 2 – uv - ferramenta de projetos para python (usado para criar esse projeto - requer instalação prévia local)

```powershell
uv sync
```

---

## Comandos de execução

```powershell
# Um gestor
teste-tecnico-bcp-pedro-gomes-braz JGP

# Lista de gestores (use aspas para nomes com espaço)
teste-tecnico-bcp-pedro-gomes-braz BTG Ativa Capitania

# Modo interativo ( pergunta os nomes, separados por vírgula)
teste-tecnico-bcp-pedro-gomes-braz
```

Com `uv`:

```powershell
uv run teste-tecnico-bcp-pedro-gomes-braz JGP
```

O resultado é exibido no terminal e salvo em Excel em `data/output/resultado_AAAAMMDD_HHMMSS.xlsx`

---

## Demonstração – execução de exemplo

Entrada:

```powershell
teste-tecnico-bcp-pedro-gomes-braz "AZ Quest" Bocaina GHT4
```

Saída:

```
================================================================================
CONSULTA: AZ Quest
================================================================================

AZ QUEST INFRA LTDA.
  Custodiantes distintos: 2  (com fundos ativos: 1)
  Total de fundos:        4  (ativos: 4)

                                                        CUSTODIANTE  QTD_FUNDOS  QTD_FUNDOS_ATIVOS
                                              BNY MELLON BANCO S.A.           4                  4
S3 CACEIS BRASIL DISTRIBUIDORA DE TITULOS E VALORES MOBILIARIOS S.A           1                  0

AZ QUEST INVESTIMENTOS LTDA.
  Custodiantes distintos: 13  (com fundos ativos: 5)
  Total de fundos:        203  (ativos: 92)

                                         CUSTODIANTE  QTD_FUNDOS  QTD_FUNDOS_ATIVOS
                               BNY MELLON BANCO S.A.         107                 28
                                 BANCO BRADESCO S.A.          73                 15
                                  ITAU UNIBANCO S.A.          47                 28
                               BANCO BTG PACTUAL S/A          42                 20
                   KIRTON BANK S.A. - BANCO MÚLTIPLO           5                  0
                                    CITIBANK DTVM SA           2                  1
            BRADESCO-KIRTON CORRETORA DE CÂMBIO S.A.           2                  0
                                 BANCO DAYCOVAL S.A.           1                  0
            BANCO DE INVESTIMENTOS UBS (BRASIL) S.A.           1                  0
                                  BANCO FINAXIS S.A.           1                  0
                       BANCO SANTANDER (BRASIL) S.A.           1                  0
                                     BANCO SAFRA S/A           1                  0
NEON CORRETORA DE TITULOS E VALORES MOBILIARIOS S.A.           1                  0

AZ QUEST MZK INVESTIMENTOS MACRO E CRÉDITO LTDA.
  Custodiantes distintos: 8  (com fundos ativos: 5)
  Total de fundos:        78  (ativos: 52)

                                                        CUSTODIANTE  QTD_FUNDOS  QTD_FUNDOS_ATIVOS
                                              BNY MELLON BANCO S.A.          62                 41
                                                 ITAU UNIBANCO S.A.          14                  4
                                                BANCO BRADESCO S.A.          13                  3
                                              BANCO BTG PACTUAL S/A           5                  0
S3 CACEIS BRASIL DISTRIBUIDORA DE TITULOS E VALORES MOBILIARIOS S.A           5                  3
                                                BANCO DAYCOVAL S.A.           1                  1
                                                    BANCO SAFRA S/A           1                  0
                                  KIRTON BANK S.A. - BANCO MÚLTIPLO           1                  0

AZ QUEST PANORAMA LTDA.
  Custodiantes distintos: 5  (com fundos ativos: 2)
  Total de fundos:        6  (ativos: 4)

                                                   CUSTODIANTE  QTD_FUNDOS  QTD_FUNDOS_ATIVOS
APEX GROUP DISTRIBUIDORA DE TÍTULOS E VALORES MOBILIÁRIOS S.A.           2                  0
                                         BANCO BTG PACTUAL S/A           2                  0
                                           BANCO DAYCOVAL S.A.           2                  2
                                         BNY MELLON BANCO S.A.           2                  2
    VORTX DISTRIBUIDORA DE TITULOS E VALORES MOBILIARIOS LTDA.           2                  0

AZ Quest Prev Ltda.
  Custodiantes distintos: 4  (com fundos ativos: 4)
  Total de fundos:        30  (ativos: 30)

          CUSTODIANTE  QTD_FUNDOS  QTD_FUNDOS_ATIVOS
BNY MELLON BANCO S.A.          19                 19
   ITAU UNIBANCO S.A.           8                  8
  BANCO BRADESCO S.A.           4                  2
      BANCO SAFRA S/A           1                  1
  [aviso] Termo corresponde a 5 gestores: AZ QUEST INVESTIMENTOS LTDA., AZ QUEST MZK INVESTIMENTOS MACRO E CRÉDITO LTDA., AZ Quest Prev Ltda., AZ QUEST INFRA LTDA., AZ QUEST PANORAMA LTDA.

================================================================================
CONSULTA: Bocaina
================================================================================

BOCAINA CAPITAL GESTORA DE RECURSOS LTDA.
  Custodiantes distintos: 2  (com fundos ativos: 2)
  Total de fundos:        17  (ativos: 17)

          CUSTODIANTE  QTD_FUNDOS  QTD_FUNDOS_ATIVOS
BANCO BTG PACTUAL S/A          15                 15
  BANCO DAYCOVAL S.A.           2                  2

================================================================================
CONSULTA: GHT4
================================================================================

GHT4 ASSET MANAGEMENT LTDA.
  Custodiantes distintos: 4  (com fundos ativos: 3)
  Total de fundos:        9  (ativos: 9)

          CUSTODIANTE  QTD_FUNDOS  QTD_FUNDOS_ATIVOS
BANCO BTG PACTUAL S/A           4                  4
BNY MELLON BANCO S.A.           3                  3
  BANCO BRADESCO S.A.           2                  0
   ITAU UNIBANCO S.A.           2                  2

GHT4 WEALTH MANAGEMENT LTDA.
  Custodiantes distintos: 11  (com fundos ativos: 3)
  Total de fundos:        62  (ativos: 41)

                                                        CUSTODIANTE  QTD_FUNDOS  QTD_FUNDOS_ATIVOS
                                                 ITAU UNIBANCO S.A.          42                 21
                                              BANCO BTG PACTUAL S/A          30                 17
                                                BANCO BRADESCO S.A.          15                  3
                                                  BANCO GENIAL S.A.           4                  0
                                              BNY MELLON BANCO S.A.           2                  0
                                               BANCO DO BRASIL S.A.           1                  0
                                                        BRB DTVM SA           1                  0
                                  PLANNER CORRETORA DE VALORES S.A.           1                  0
                                              POSITIVA CONSULT S.A.           1                  0
S3 CACEIS BRASIL DISTRIBUIDORA DE TITULOS E VALORES MOBILIARIOS S.A           1                  0
  TIVIO CAPITAL DISTRIBUIDORA DE TITULOS E VALORES MOBILIARIOS S.A.           1                  0
  [aviso] Termo corresponde a 2 gestores: GHT4 WEALTH MANAGEMENT LTDA., GHT4 ASSET MANAGEMENT LTDA.

================================================================================
EXCEÇÕES
================================================================================
- "AZ Quest": Termo corresponde a 5 gestores: AZ QUEST INVESTIMENTOS LTDA., AZ QUEST MZK INVESTIMENTOS MACRO E CRÉDITO LTDA., AZ Quest Prev Ltda., AZ QUEST INFRA LTDA., AZ QUEST PANORAMA LTDA.
- "GHT4": Termo corresponde a 2 gestores: GHT4 WEALTH MANAGEMENT LTDA., GHT4 ASSET MANAGEMENT LTDA.
```

Dados baixados em: 18:38, 30/11/2026. 

Como ler o resultado:

- Para cada termo consultado, é exibido um bloco por gestor encontrado, com o resumo (custodiantes
  distintos e total de fundos) e o detalhamento por custodiante.
- `QTD_FUNDOS` considera todo o histórico; `QTD_FUNDOS_ATIVOS` considera apenas os vínculos vigentes.
- No resumo, os valores entre parênteses consideram apenas os vínculos vigentes: quantos custodiantes
  ainda têm fundos ativos do gestor e quantos fundos do gestor estão ativos.
- `"AZ Quest"` e `"GHT4"` correspondem a mais de um gestor na base da CVM. Os resultados são apresentados
  separadamente por gestor e a situação é registrada na seção Exceções.

---

## Premissas adotadas

1. Ligação entre as bases. O vínculo é feito pelo CNPJ do fundo: Gestor → CNPJ do fundo → Custodiante.

2. Busca por nome. O termo informado é procurado como parte do nome do gestor, sem diferenciar maiúsculas e minúsculas e ignorando acentos (ex.: `Gávea` encontra `GAVEA`; `Itaú` encontra `ITAU`).
   
3. Termo com mais de um gestor. Quando o termo corresponde a vários gestores (ex.: `AZ Quest`, `GHT4`), todos são apresentados, separadamente, e a ambiguidade é registrada como exceção. 

4. Base histórica. Os arquivos `cad_fi_hist_*` registram todo o histórico de vínculos. A contagem principal considera todos os vínculos, ativos e encerrados.

5. Vínculo ativo. Um vínculo é considerado ativo quando nem o gestor nem o custodiante possuem data de fim (`DT_FIM_GESTOR` e `DT_FIM_CUSTODIANTE` vazias).

6. Contagem de fundos. Os fundos são contados por CNPJ distinto. Um mesmo fundo pode aparecer em várias linhas da base histórica e é contado uma única vez.

7. Total de fundos do gestor. É o número de CNPJs distintos do gestor, não a soma das quantidades por custodiante. Um fundo que trocou de custodiante aparece no detalhamento de cada um deles, mas só uma vez no total.

8. Custodiante não informado. Registros sem nome de custodiante são desconsiderados. 

9. Gestor não localizado. É registrado na seção Exceções e não interrompe a consulta dos demais gestores da lista.

10. Se o download falhar e já existir uma cópia local válida, ela é utilizada e exibe um aviso.

### Limitações

- Termos genéricos (ex.: `BB`, `XP`, `Verde`) podem corresponder a gestores sem relação com a instituição pretendida.
- renomeações, “LTDA” × “S.A.” são tratadas como gestores distintos.
- O cruzamento não verifica se os períodos de gestão e de custódia se sobrepõem. Na visão histórica, um custodiante anterior à entrada do gestor no fundo pode ser contabilizado; a visão de fundos ativos não tem essa limitação.

## Uso de IA:

Nome da Ferramenta: Claude - Anthropic
Modelo: Claude Opus 5.5 

Finalidade e Escopo:

- Uso para dúvidas sobre os métodos das bibliotecas utilizadas.
- Auxílio na criação de tratamento de falhas de conexão ou download e arquivos inválidos (manipulação de zip).
- Auxílio nas normalizações e criação de avisos sobre os testes.
- Criação da visualização no terminal.
- Auxílio para visualização em Excel.
- Ajuda na estruturação da função main.
- Revisão do código. 

Partes produzidas diretamente:

- Estrutura do projeto.
- Scrapping e download dos dados.
- Leitura dos csvs e tranformação em pd.Dataframe.
- Lógica do cruzamento das bases, validação de entrada, detalhes do gestor (indicadores).
- Consulta dos gestores.

Validadação:

- Todo o código sugerido pela IA foi revisado, adaptado e testado.
- Execução das consultas de exemplo e conferência dos resultados apresentados.