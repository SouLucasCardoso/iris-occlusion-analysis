# Iris Occlusion Analysis

Análise experimental da influência da quantidade e da posição de oclusões parciais da íris na identificação ocular. O sistema utiliza segmentação automática, representações RGB e polares e combinação de descritores de redes neurais.

**Autores:** Lucas Cardoso Rodrigues e Rodrigo Ramos Silva — Engenharia de Computação, UniSatc.

## Pergunta de pesquisa

Como a identificação correta e as falsas correspondências variam ao encobrir de 1% a 31% da região anotada da íris? O efeito muda entre oclusões superiores e inferiores de mesma área, mantendo cadastro, modelos e limiar fixos?

Cada identidade corresponde a **pessoa + lado do olho**. Uma fotografia de consulta é comparada com 16 olhos cadastrados do mesmo lado. O estudo avalia a sensibilidade desse sistema e protocolo; não estabelece um mínimo anatômico universal nem um efeito causal de doenças.

## Resultados principais

A grade final de 08/11/2026 contém **63 condições**: controle e 31 níveis de oclusão em cada posição. Cada condição mantém 486 consultas e 7.290 pares entre olhos diferentes, incluindo falhas.

| Condição | Rank-1 | TAR | FMR |
|---|---:|---:|---:|
| Sem oclusão adicional | 91,15% | 92,39% | 0,86% |
| 30% de oclusão superior | 69,96% | 69,96% | 2,10% |
| 30% de oclusão inferior | 33,54% | 32,30% | 3,47% |

Rank-1 mede a identificação correta em primeiro lugar; TAR, a aceitação do par genuíno; FMR, a aceitação indevida de pares de olhos diferentes. Os critérios operacionais são Rank-1 ≥ 90%, TAR ≥ 90% e FMR ≤ 1%. A última condição aprovada antes da primeira falha foi 100% preservados na posição superior e 99% na inferior, no passo inteiro desta grade.

Os percentuais de área referem-se aos pixels originalmente anotados na fotografia, e não à área anatômica completa ou diretamente ao indicador da ISO/IEC 29794-6:2015. A reutilização dos dados durante o desenvolvimento limita a independência dos resultados. Os intervalos e o teste de 70% versus 69% preservados estão em [resultados e interpretação](docs/results.md).

Fontes: [tabela completa](results/grade_densa_analise_2026-11-08/tabela_completa.csv), [auditoria final](results/grade_densa_analise_2026-11-08/AUDITORIA_FINAL.json) e [registros da grade](results/grade_densa_1a31_2026-11-08/resultados.json). Os relatórios de outubro preservam os números de suas próprias rodadas; não substituem a grade final.

## Organização

| Diretório | Conteúdo |
|---|---|
| `src/` | Algoritmos e scripts científicos de preparação, treinamento, avaliação e análise |
| `tests/` | Testes sintéticos dos componentes e verificação dos resultados agregados |
| `scripts/` | Execução, resumo dos resultados e validação do repositório |
| `configs/` | Critérios experimentais de avaliações complementares |
| `requirements/` | Dependências e registro do ambiente histórico |
| `results/` | Protocolos, métricas, auditorias e fontes arquivadas por rodada |
| `docs/` | Método, dados, reprodução, referências e histórico científico |
| `data/` | Instruções de aquisição; dados efetivos permanecem locais |

## Conferir os resultados sem dados biométricos ou GPU

Com Python 3.12, a verificação das tabelas agregadas usa apenas a biblioteca padrão:

```console
git clone https://github.com/SouLucasCardoso/iris-occlusion-analysis.git
cd iris-occlusion-analysis
python scripts/summarize_results.py
python scripts/check_repository.py
python -m unittest discover -s tests -p test_repository.py
```

Para gerar o gráfico a partir da tabela publicada, instale as dependências de análise em um ambiente virtual:

```console
python -m venv .venv
# Ative .venv antes de continuar (instruções abaixo).
python -m pip install -r requirements/analysis.txt
python scripts/summarize_results.py --plot curva_reproduzida.png
```

Ative `.venv` antes de instalar: `./.venv/Scripts/Activate.ps1` no PowerShell ou `source .venv/bin/activate` em sistemas POSIX. O ambiente completo de inferência foi usado em Windows com GPU NVIDIA; a execução integral em outros sistemas não foi validada.

## Executar os componentes científicos

Use o mesmo ponto de entrada a partir da raiz do clone:

```console
python scripts/run.py preparar_dados --help
python scripts/run.py treinar_segmentacao_ubipr --help
python scripts/run.py avaliar_candidato_congelado --help
```

Esses módulos precisam das dependências de pesquisa e, conforme a tarefa, dos dados e pesos descritos em [reprodução](docs/reproducibility.md). `preparar_dados` prepara MMU e UBIPr; o MMU é um controle histórico de segmentação, e a avaliação principal utiliza UBIPr. Em PowerShell, `./run.ps1 MODULE [argumentos]` oferece a mesma execução usando `.venv` quando disponível.

**Clonar o repositório permite conferir o código e os agregados, mas não reproduz sozinho toda a inferência.** Fotografias, manifestos locais, checkpoints e escores individuais não estão integralmente distribuídos. Um novo treinamento produz outra execução e pode gerar resultados diferentes. Não se deve executar novamente um ensaio sobre seu diretório histórico.

## Documentação e citação

- [Método e definições](docs/methodology.md)
- [Resultados e alcance](docs/results.md)
- [Dados, modelos e disponibilidade](docs/data-availability.md)
- [Ambiente e reprodução](docs/reproducibility.md)
- [Histórico científico revisado](docs/research-log/README.md)
- [Índice da documentação técnica](docs/README.md)

Os metadados de citação estão em [CITATION.cff](CITATION.cff). O manuscrito está em preparação para submissão; este repositório não atribui DOI ou status de publicação ao artigo. Dados e modelos de terceiros mantêm seus próprios termos. Não foi definida uma licença geral de redistribuição do código nesta versão.
