# Ambiente e reprodução

## Três operações distintas

1. **Conferir agregados publicados:** biblioteca padrão do Python; nenhuma fotografia ou GPU é necessária.
2. **Executar testes sintéticos e gerar gráficos:** dependências de análise e, para parte dos componentes, bibliotecas de aprendizado de máquina. Não exige os dados pessoais da pesquisa.
3. **Repetir treinamento ou inferência completos:** requer dados originais, manifestos reconstruídos, checkpoints registrados e modelos externos. Esses recursos não estão integralmente publicados.

## Ambiente

O projeto foi executado em Windows, Python 3.12 e NVIDIA RTX 3050 Laptop de 6 GB. As rodadas têm ambientes próprios; o registro histórico cu126 não deve ser apresentado como o ambiente de todos os ensaios SAM3.1/cu130. Os [registros da grade final](../results/ambiente_grade_densa_2026-11-08.json) e o [lock histórico](../requirements/windows-historical.lock.txt) documentam versões, não uma instalação limpa validada em qualquer equipamento.

```console
python -m venv .venv
# Ative .venv conforme o sistema operacional.
python -m pip install -r requirements/analysis.txt
python scripts/summarize_results.py --plot curva_reproduzida.png
```

Para pesquisa com redes neurais, use [requirements/research.txt](../requirements/research.txt) e os requisitos opcionais de [SAM 3](../requirements/sam3.txt) ou [SAM3.1](../requirements/sam3-2026-11-03.txt). Instale o par PyTorch/torchvision compatível com a máquina e consulte o registro da rodada que pretende comparar. A compatibilidade completa em outra máquina precisa ser verificada; uma instalação genérica não equivale a reprodução numérica.

## Caminhos e execução

```console
python scripts/run.py preparar_dados --help
python scripts/run.py treinar_segmentacao_ubipr --help
python scripts/run.py avaliar_candidato_congelado --help
```

O lançador resolve o módulo em `src/`, adiciona os caminhos de importação e usa a raiz do repositório como diretório de trabalho. `data/` armazena recursos locais; `results/` organiza saídas por rodada. O resolvedor de caminhos também interpreta o prefixo histórico `outputs/` em metadados e nomes simples de módulos Python.

O exemplo abaixo inicia **outra rodada**, sem sobrescrever resultados concluídos:

```console
python scripts/run.py treinar_segmentacao_ubipr --no-download --epochs 30 --batch-size 8 --base-channels 8 --seed 42 --output-dir results/reproduction/unet
```

O lote de referência da U-Net foi 32; o valor 8 acima é um exemplo conservador para uma nova execução e não promete equivalência. O treinamento da segmentação não treina automaticamente os extratores de identidade.

## Verificações

```console
python scripts/check_repository.py
python -m unittest discover -s tests -p test_repository.py
python scripts/run.py -m unittest discover -s tests
```

O último comando inclui componentes opcionais e exige suas dependências. Os testes usam dados sintéticos; não devem iniciar um treinamento completo. A validação da reorganização é registrada em [verificação da estrutura](verification.md).

## Proveniência histórica

As fontes atuais foram adaptadas à nova estrutura. Isso altera seus hashes de arquivo, ainda que as alterações de caminho não sejam uma nova avaliação científica. As cópias de fontes em `results/` e os protocolos mantêm os identificadores originais. Um hash de uma fonte histórica não deve ser substituído pelo hash da versão reorganizada para forçar uma auditoria a passar.

Caminhos absolutos e nomes antigos dentro dos registros arquivados descrevem a execução original. Não são instruções de instalação. Auditorias completas baseadas em hashes antigos também exigem as fontes e os artefatos exatos daquela rodada. A conferência pública dos agregados é independente dessa disponibilidade e não é apresentada como repetição da inferência.
