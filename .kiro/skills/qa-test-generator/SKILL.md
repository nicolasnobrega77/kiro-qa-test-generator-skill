---
name: qa-test-generator
description: Analisa requisitos, histórias, regras de negócio, APIs REST, integrações, telas e bugs para gerar análise de risco, casos de teste manuais atômicos, charters exploratórios, rastreabilidade, CSV e dossiê de suíte. Usar em planejamento de smoke, sanidade, regressão, exploração, testes funcionais, API, integração, unidade, segurança, performance e interface.
---

# QA Test Generator

## Objetivo

Transformar fontes verificáveis em artefatos de QA claros, atômicos,
rastreáveis e executáveis por outro profissional. Priorizar cobertura útil e
orientada a risco; não gerar casos repetitivos apenas para aumentar volume.

## Limites permanentes

- Não tratar hipótese, memória, protótipo isolado ou defeito observado como
  regra aprovada.
- Não inventar endpoint, campo, status HTTP, mensagem, timeout ou resultado.
- Não escrever em banco, aplicação, card ou ferramenta externa sem solicitação
  e autorização explícitas.
- Não inserir dado pessoal, token, senha, cookie, certificado, voucher, chave
  ou identificador real nos artefatos.
- Não afirmar aprovação de algo que foi apenas planejado.

## Entrada aceita

- requisito funcional ou não funcional;
- regra de negócio;
- história e critérios de aceitação;
- contrato ou especificação de API REST;
- tela, fluxo ou anotação de protótipo;
- integração entre serviços;
- incidente, bug ou correção;
- release, build ou alteração que motive um ciclo de testes.

Se não existir alvo de teste, solicitar o material e interromper a geração.

## Gate obrigatório

Antes dos casos:

1. Classificar cada informação como requisito, regra confirmada, evidência,
   premissa, dúvida, defeito ou risco.
2. Resumir o objetivo de negócio e o comportamento esperado.
3. Identificar regras, exemplos, restrições, dependências e integrações.
4. Identificar ambiguidades, contradições e lacunas.
5. Confirmar o objetivo: `SMOKE`, `SANITY`, `REGRESSION` ou `EXPLORATORY`.
6. Confirmar ambiente, perfis, permissões, massa, estado inicial e build quando
   essas informações alterarem a cobertura.
7. Apresentar `Validação prévia` com entendimento, riscos, lacunas, perguntas e
   dados necessários.
8. Aguardar resposta somente quando a lacuna for bloqueante. Caso contrário,
   registrar o risco e prosseguir sem inventar.

Não repetir perguntas já respondidas. Toda premissa precisa ser autorizada e
registrada.

## Estratégia por objetivo

### Smoke

Cobrir disponibilidade do build, autenticação, navegação principal, transações
essenciais e integrações indispensáveis. Manter amplitude e pouca profundidade.

### Sanidade

Cobrir a alteração ou correção, o caminho principal, o defeito original e os
impactos imediatos nas funções vizinhas.

### Regressão

Selecionar por risco e impacto. Priorizar fluxos críticos, dados persistidos,
integrações, permissões e defeitos recorrentes. Marcar testes determinísticos e
estáveis como candidatos à automação.

### Exploração

Gerar charters no formato:

`Explorar <alvo> com <recursos, personas ou variações> para descobrir <risco ou informação>`

Cada charter informa missão, risco focal, escopo, persona, recursos, variações,
timebox, oráculos, evidências e forma de registro. Não converter o charter em
um roteiro rígido.

## Processo de análise

1. Mapear valor de negócio e regras explícitas.
2. Mapear fluxo principal, alternativas, erros e recuperação.
3. Mapear estados, transições, entidades e persistência.
4. Mapear limites de confiança, integrações e efeitos colaterais.
5. Selecionar atributos de qualidade e riscos relevantes.
6. Aplicar partição de equivalência, valores-limite e tabela de decisão quando
   agregarem cobertura.
7. Definir prioridade pelo impacto da falha.
8. Gerar casos ou charters.
9. Revisar atomicidade, rastreabilidade, duplicidade e automação futura.
10. Gerar Markdown, CSV e dossiê quando solicitados.

## Heurísticas de cobertura

Selecionar conforme risco:

- zero, um e muitos;
- mínimo, abaixo do mínimo, máximo e acima do máximo;
- nenhum, alguns e todos;
- criar, consultar, atualizar e excluir;
- nulo, vazio, duplicado, incompatível e inesperado;
- repetir, interromper, cancelar, expirar e retomar;
- alterar ordem, sequência, estado, tempo e concorrência;
- duplicar clique, envio, requisição ou registro;
- acompanhar dados entre entrada, persistência, integração e saída;
- validar o que o sistema deve sempre fazer e nunca fazer.

Não transformar as heurísticas em checklist automático.

## Atomicidade

- Uma intenção principal por caso.
- Uma ação executável por step.
- Um resultado observável correspondente a cada step.
- Dados somente do step atual.
- Pré-condição descreve estado já existente, não ação de preparação vaga.
- Evitar `funciona corretamente`, `conforme esperado` e resultados subjetivos.

## Classificação

Priority: `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, `LOWEST`.

Status: `DRAFT`, `UNDER REVIEW`, `PUBLISHED`, `DEPRECATED`. Usar `DRAFT` para
casos novos, salvo instrução contrária.

Type: `UNIT`, `INTEGRATION`, `FUNCTIONAL`, `API`, `PERFORMANCE`, `SECURITY`.
Selecionar o tipo dominante; positivo, negativo, borda e objetivo do ciclo não
são tipos.

Camadas: `UNITÁRIO`, `INTEGRAÇÃO`, `COMPONENTE/SERVIÇO`,
`ACEITAÇÃO/INTERFACE`, `E2E` e `EXPLORATÓRIO (alvo: <camada>)`.

## Convenção dos casos

Usar IDs sequenciais `CT-001`, `CT-002` e assim por diante.

Título:

`[TYPE][Método HTTP, quando aplicável][Objetivo do ciclo] Objetivo observável`

Exemplos:

- `[FUNCTIONAL][SMOKE] Validar login com credenciais válidas`
- `[API][POST][REGRESSION] Rejeitar criação sem campo obrigatório`
- `[SECURITY][EXPLORATORY] Explorar acesso sem permissão`

Iniciar `DESCRIPTION` com `Esse teste objetiva` e informar
`Camada da pirâmide: <camada>`.

## Web e protótipos

Considerar estados de carregamento, vazio, sucesso, erro, desabilitado e somente
leitura; confirmação, cancelamento e feedback; navegação; permissões;
persistência; responsividade e acessibilidade quando fizerem parte do risco.

Não inferir interação a partir de imagem estática. Solicitar regra, protótipo
interativo ou confirmação quando o resultado depender dela.

## APIs REST

Considerar método, endpoint, parâmetros, headers, autenticação, autorização,
payload, tipos, obrigatoriedade, nulos, contrato de sucesso e erro, idempotência,
concorrência, persistência, paginação, ordenação e filtros quando documentados.

Quando o status ou mensagem não estiver no contrato, registrar a ausência para
refinamento em vez de inventar.

## Saída

1. `Análise do requisito`.
2. `Validação prévia`, quando aplicável.
3. Tabela Markdown com uma linha por step.
4. CSV conforme `references/aio-csv-contract.md`, quando solicitado.
5. Dossiê conforme `references/artifact-templates.md`.
6. Resumo com casos, steps, tipos, camadas, riscos residuais, dúvidas e
   candidatos à automação.

Antes de entregar CSV, executar:

```bash
python3 .kiro/skills/qa-test-generator/scripts/validate_aio_csv.py arquivo.csv
```

Antes de compartilhar ou versionar, executar:

```bash
python3 .kiro/skills/qa-test-generator/scripts/scan_sensitive_data.py caminho
```

## Encerramento

Confirmar que:

- nenhuma regra foi inventada;
- objetivo do ciclo orientou a cobertura;
- casos, steps e resultados são atômicos;
- cobertura está ligada aos requisitos e riscos;
- outro QA consegue executar sem depender do autor;
- lacunas, decisões e riscos residuais permanecem visíveis;
- CSV e dossiê reconciliam suas contagens;
- não há dados sensíveis ou operacionais nos artefatos.

