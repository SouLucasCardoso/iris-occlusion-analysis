# Acesso aos modelos externos

Modelos externos utilizados em rodadas de pesquisa podem exigir aceite dos termos no depósito oficial e autenticação local. A obtenção de parâmetros não substitui os checkpoints treinados da U-Net e dos extratores de identidade.

O script `baixar_modelos.py` registra origem, revisão e hashes dos recursos. Consulte sua interface a partir da raiz:

```console
python scripts/run.py baixar_modelos --help
```

O SAM 3 e os parâmetros SAM3.1 são identificados separadamente nos protocolos. Os registros de 03/11/2026 indicam código oficial na revisão `f1647e8d0c1d280991f4d1b7d974c2704537fe66` e checkpoint na revisão `daa63191845a41281374e725f4c9e51c7a824460`. Esses identificadores descrevem a rodada histórica; não representam uma alegação de versão mais recente.

Uma nova rodada deve usar um ambiente separado, verificar a compatibilidade do carregamento e registrar novamente versões e hashes. Os termos de dados, código externo e pesos permanecem independentes. Credenciais não integram o repositório.

Consulte [dados e disponibilidade](../data-availability.md) e [reprodução](../reproducibility.md).
