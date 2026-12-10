# Verificação da reorganização

Conferência local concluída em 09/12/2026:

- 236 testes sintéticos aprovados no ambiente de pesquisa existente, com execução em CPU e acesso remoto aos modelos desabilitado.
- Sintaxe de 389 arquivos Python conferida.
- 96 documentos e 389 links locais verificados, sem destinos quebrados.
- Consistência entre a tabela e as contagens originais das 63 condições confirmada, com os denominadores de 486 consultas e 7.290 pares preservados.
- 1.125 registros experimentais anteriores preservados byte a byte durante a mudança para `results/`.
- Interfaces de preparação dos dados e avaliação congelada verificadas com `--help`; metadados de citação carregados como YAML.
- Gráfico de estimativas pontuais regenerado a partir dos agregados, sem executar inferência ou recalcular os intervalos de bootstrap.

Foram retirados 225 arquivos de demonstração móvel, agendas, rascunhos de manuscrito, cópias de transporte e operação específica da máquina. Os relatórios científicos mantidos foram revisados; valores de rodadas anteriores não foram substituídos pelos da grade final.

Os comandos abaixo conferem a estrutura pública e a consistência das contagens da grade, sem executar nova inferência:

```console
python scripts/check_repository.py
python -m unittest discover -s tests -p test_repository.py -v
python scripts/summarize_results.py --json
```

O histórico de treinamento e os parâmetros do reconhecedor não são alterados por essas verificações. A versão reorganizada do código deve registrar novos hashes em novas execuções; os hashes das rodadas anteriores permanecem nos registros originais.

A verificação de estrutura e agregados também está configurada no workflow de integração contínua. A instalação limpa do ambiente completo em outra máquina e a repetição integral da inferência continuam fora desta conferência; sua disponibilidade está descrita em [reprodução](reproducibility.md).
