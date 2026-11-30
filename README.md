# Kiro QA Test Generator Skill

Skill pública para o Kiro transformar requisitos verificáveis em análise de
risco, casos de teste atômicos, charters exploratórios, CSV de importação e um
dossiê resumido da suíte.

## Instalação no projeto

Copie a pasta da skill para a raiz do projeto:

```text
seu-projeto/
└── .kiro/
    └── skills/
        └── qa-test-generator/
```

Este repositório já entrega essa estrutura em
`.kiro/skills/qa-test-generator/`.

## Princípios

- não transforma hipótese em regra de negócio;
- valida lacunas antes de gerar testes;
- prioriza cobertura orientada a risco em vez de volume;
- mantém uma intenção principal por caso e uma ação por step;
- não cria códigos HTTP, mensagens, endpoints ou contratos ausentes;
- gera dados sintéticos e impede a inclusão de segredos reais;
- valida os artefatos localmente antes da entrega.

## Uso sugerido no Kiro

```text
Analise o requisito em examples/requirement.md usando a skill
qa-test-generator. Primeiro faça a validação prévia. Após minha confirmação,
gere casos para regressão, o CSV e o dossiê da suíte.
```

## Validação local

```bash
python3 .kiro/skills/qa-test-generator/scripts/validate_aio_csv.py arquivo.csv
python3 .kiro/skills/qa-test-generator/scripts/scan_sensitive_data.py .
```

O uso de nomes de campos de uma ferramenta de gestão de testes não implica
integração automática. A importação continua sendo uma ação humana.

