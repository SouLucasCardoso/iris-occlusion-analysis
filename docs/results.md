# Resultados consolidados e interpretação

## Grade principal — 08/11/2026

Fonte: [tabela completa](../results/grade_densa_analise_2026-11-08/tabela_completa.csv), [auditoria](../results/grade_densa_analise_2026-11-08/AUDITORIA_FINAL.json) e [contagens por condição](../results/grade_densa_1a31_2026-11-08/resultados.json).

| Oclusão | Posição | Rank-1 | TAR | FMR |
|---|---|---:|---:|---:|
| 0% | Controle | 91,15% | 92,39% | 0,86% |
| 1% | Superior | 89,92% | 92,18% | 0,88% |
| 1% | Inferior | 90,95% | 91,15% | 0,89% |
| 30% | Superior | 69,96% | 69,96% | 2,10% |
| 30% | Inferior | 33,54% | 32,30% | 3,47% |
| 31% | Superior | 69,34% | 70,99% | 2,02% |
| 31% | Inferior | 32,51% | 29,42% | 3,53% |

![Rank-1 e FMR na grade completa](../results/grade_densa_analise_2026-11-08/curva_area_identificacao.png)

Fonte da figura: do autor (2026), resultados agregados da grade principal. As regiões sombreadas representam intervalos descritivos por participante.

As 63 condições mantêm 486 consultas e 7.290 pares não genuínos. Sem oclusão adicional, são 443 acertos, 449 aceitações genuínas, 435 consultas corretas e aceitas simultaneamente e 63 falsas correspondências. O sucesso conjunto é 89,51%, abaixo de 90%, embora os três critérios marginais sejam atendidos.

## Quantidade, posição e fronteira

A perda de área acompanha degradação geral do Rank-1 e aumento das falsas correspondências, sem monotonicidade estrita em todos os pontos. Oclusões de mesma área produziram resultados diferentes. Com perda de 30%, a diferença de Rank-1 entre posições é 36,42 pontos percentuais.

A fronteira é a última condição aprovada antes da primeira falha, percorrendo a grade desde o controle. No passo inteiro, resulta em 100% preservados na posição superior e 99% na inferior. Isso não determina percentuais intermediários não avaliados nem um mínimo universal.

A passagem de 30% para 31% de perda reduz o Rank-1 em 0,62 ponto percentual na posição superior e 1,03 na inferior. Os intervalos de 95% são, respectivamente, −1,81 a 3,12 e −2,88 a 5,21 pontos. Incluem zero: não há evidência de uma ruptura específica nesse passo, sem demonstração de equivalência.

## Separação das rodadas

A referência histórica de outubro contém 444/486 acertos (91,36%) e 64/7.290 falsas correspondências (0,88%); sua grade irregular inclui perda superior de 0,5%, com fronteira de 99,5%. A grade final recalculou o controle e utiliza somente seus próprios resultados. Não se combinam controles de execuções diferentes.

Os ensaios SAM3.1 e clínicos são complementares. Ganho de Dice não garantiu os critérios completos de reconhecimento. As quatro consultas clínicas de dois olhos e o ajuste de escala posterior às falhas não permitem estimar desempenho clínico ou atribuir causalidade às doenças. Os [relatórios datados](research-log/README.md) conservam seus denominadores e contextos.

## Reproduzir a conferência dos agregados

```console
python scripts/summarize_results.py
python -m unittest discover -s tests -p test_repository.py
```

Essa conferência recalcula percentuais e fronteiras a partir dos registros publicados. Ela não reexecuta a segmentação, a inferência dos nove componentes ou o bootstrap a partir dos escores individuais.
