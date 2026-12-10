# Dados, modelos e disponibilidade

## O que está disponível no clone

Código de pesquisa, testes sintéticos, protocolos, métricas agregadas, auditorias, históricos de treinamento selecionados e referências. Os registros da grade final foram incorporados da cópia local do estudo com seus hashes preservados.

Não há distribuição integral de fotografias, máscaras, manifestos com caminhos locais, checkpoints, caches ou escores por imagem. A ausência desses artefatos impede uma repetição integral da inferência somente com o clone. Cópias de recuperação e dados privados não integram a árvore de publicação.

## Bases utilizadas

| Base | Papel | Fonte |
|---|---|---|
| UBIPr Single Eyes Segmented | Base principal de segmentação e identificação; 11.018 fotos de 261 pessoas | [Universidade da Beira Interior](https://iris.di.ubi.pt/ubipr.html), Padole e Proença (2012) |
| MMU e máscaras | Controle histórico de segmentação, 450 pares | [Distribuição das imagens](https://www.kaggle.com/datasets/naureenmohammad/mmu-iris-dataset), [máscaras](https://github.com/jkozlova/Masks-for-MMU-Iris-dataset) |
| SLP-VLD v3 | Extensão clínica exploratória com rótulos dos autores | [Qian (2026), Figshare](https://doi.org/10.6084/m9.figshare.32576697.v3) |
| CatScreen, SLID e Nuclear Cataract v2 | Auditorias complementares de elegibilidade e limites dos dados | [Inventário histórico](references/datasets-e-anomalias-2026-10-27.md) |

A distribuição UBIPr informa CC BY-NC-SA 4.0. O catálogo SLP-VLD arquivado durante a pesquisa registra CC BY 4.0; as condições da distribuição e da versão efetivamente obtida devem acompanhar sua reutilização. As condições do MMU e de outras bases não são inferidas da mera disponibilidade de uma cópia. Os rótulos clínicos não foram produzidos por nova avaliação médica neste projeto.

Fotografias exemplares previamente incluídas nos relatórios mantêm seus créditos e fontes. Não se concede licença sobre imagens, modelos ou textos de terceiros por meio deste repositório.

## Pesos e ambiente

A [configuração congelada](../results/candidato_congelado_2026-10-21/CONGELADO.json) identifica pesos e calibração. O [avaliador](../src/avaliar_candidato_congelado.py) verifica os hashes dos checkpoints necessários. Modelos externos podem exigir autorização e autenticação nos depósitos oficiais; tokens não devem integrar o código ou os relatórios.

A população de pré-treinamento dos parâmetros ArcIris utilizados não está documentada nos artefatos disponíveis. Não se pode excluir sobreposição de identidades. Para uma nova execução, registre versões, fontes, direitos de uso e hashes, sem substituir automaticamente recursos da rodada histórica.
