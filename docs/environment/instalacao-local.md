# Ambiente local e execução da pesquisa

A instalação operacional atual está documentada em [ambiente e reprodução](../reproducibility.md). Os requisitos foram separados em dependências de análise, pesquisa e modelos opcionais.

A configuração histórica foi Windows, Python 3.12 e GPU NVIDIA RTX 3050 Laptop de 6 GB. As rodadas preservam seus próprios registros de versões. O [lock histórico](../../requirements/windows-historical.lock.txt) não deve ser confundido com o ambiente de todos os ensaios SAM3.1/cu130.

Use `python scripts/run.py MODULE --help` a partir da raiz para consultar uma tarefa. O código não depende de um nome específico para a pasta do clone. Dados, checkpoints e caches devem ser preparados localmente conforme suas fontes e os protocolos.

Uma instalação limpa completa em outra máquina não foi validada. A conferência dos agregados e dos links da documentação pode ser executada sem bibliotecas de redes neurais, conforme a página de reprodução.
