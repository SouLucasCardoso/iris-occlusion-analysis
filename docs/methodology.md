# Método e definições

## Delineamento

Pesquisa experimental quantitativa e aplicada, com oclusões digitais controladas. Quantidade e posição da oclusão variam; cadastro, redes, pesos da combinação, calibração e limiar ficam fixos. As mesmas consultas são avaliadas em todas as condições.

## Dados e unidade de identificação

A UBIPr Single Eyes Segmented contém 11.018 fotografias de 261 pessoas. A divisão por pessoa mantém os dois olhos no mesmo conjunto: 183 pessoas/7.716 imagens de treino, 39/1.652 de validação e 39/1.650 de teste. Para reconhecimento entre sessões, a elegibilidade produz 16 pessoas/960 imagens no teste: 474 fotografias de cadastro da sessão 1 e 486 consultas da sessão 2. Na validação de reconhecimento são 480 cadastros e 482 consultas.

Uma identidade ocular é pessoa + lado do olho. Com lado informado, a busca utiliza 16 candidatos: um genuíno e 15 não genuínos. Não há fusão dos dois olhos. A busca é de conjunto fechado; não estima diretamente o risco de acesso de uma pessoa não cadastrada.

## Processamento e intervenção

A U-Net segmenta a íris em RGB 320 × 240. Sua previsão seleciona os recortes RGB 128 × 128 e 224 × 224 e a representação polar 64 × 512. A combinação utiliza sete componentes compartilhados com peso 1/8 cada e duas vistas ArcIris com peso 1/16 cada. A configuração original está em [CONGELADO.json](../results/candidato_congelado_2026-10-21/CONGELADO.json).

A anotação da fotografia original define os pixels elegíveis para a intervenção. Uma quantidade arredondada de pixels é substituída por cinza 128, por linhas de cima para baixo na oclusão superior e de baixo para cima na inferior. O restante da fotografia e o cadastro permanecem iguais. A segmentação e a geometria são recalculadas após cada intervenção: o efeito observado reúne perda de textura e alterações do processamento.

Com N pixels de referência e n encobertos, a área preservada é 100 × (N − n)/N. Se N = 0, a área fica indefinida e a imagem permanece sem alteração. As seis consultas nessa condição continuam no denominador principal. O controle mais 31 níveis em duas posições totalizam 63 condições; as repetições não adicionam participantes independentes.

## Métricas e decisões

- **Rank-1:** consultas cujo olho correto ocupa a primeira posição / consultas previstas.
- **TAR:** comparações genuínas aceitas pelo limiar / consultas previstas.
- **FMR:** pares de olhos diferentes aceitos / pares não genuínos previstos.
- **Correto e aceito:** os dois eventos ocorrem na mesma consulta. Não é equivalente a exigir separadamente Rank-1 e TAR.
- **Dice:** sobreposição da máscara prevista com a referência; não é identificação nem porcentagem de anatomia preservada.

Falhas de extração contam como rejeição/insucesso e não retiram consultas ou pares. Com 486 consultas, os critérios principais exigem pelo menos 438 acertos, 438 aceitações genuínas e no máximo 72 falsas correspondências em 7.290 pares.

As metas 90%/90%/1% são escolhas operacionais do projeto. O limiar 0,8581747485460748 foi selecionado na validação para FMR empírica ≤ 1% e congelado. Não são parâmetros impostos pela norma de qualidade. Nos ensaios posteriores de candidatos, o critério conjunto de 90% é adicional e não redefine a fronteira principal.

## Alcance

Os intervalos de 95% usam 5.000 reamostragens por participante, com cadastro fixo e condições pareadas. A validação e o teste foram reutilizados no desenvolvimento; os resultados são exploratórios. A população de pré-treinamento do ArcIris externo não está documentada nos artefatos disponíveis. A área experimental não equivale ao anel anatômico estimado na ISO/IEC 29794-6:2015, seção 6.2.1.

Fundamentos: Daugman (2004; 2007), Du et al. (2005), Hofbauer et al. (2016; 2019), Jain, Nandakumar e Ross (2005), ISO/IEC 19795-1:2021 e NISTIR 8207. Consulte a [bibliografia técnica](references/review-2026-11-05/referencias.bib) e os protocolos originais em `results/`.
