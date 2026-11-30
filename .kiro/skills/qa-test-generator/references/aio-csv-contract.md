# Contrato do CSV

Usar UTF-8 e as colunas, nesta ordem:

```text
ID,TITLE,DESCRIPTION,PRE CONDITIONS,FOLDER,OWNER,PRIORITY,STATUS,TYPE,STEP,DATA,EXPECTED RESULT
```

Regras:

- cada step ocupa uma linha física;
- repetir ID e metadados em todas as linhas do mesmo caso;
- nunca reutilizar um ID em casos diferentes no mesmo arquivo;
- `STEP`, `DATA` e `EXPECTED RESULT` representam somente a ação atual;
- usar `N/A` quando o step não exigir dado;
- escapar vírgulas, aspas e quebras conforme CSV;
- usar massa sintética ou autorizada;
- cada linha possui exatamente 12 colunas;
- cada step possui resultado esperado não vazio;
- descrição informa a camada exercitada.

A quantidade de linhas de dados deve ser igual à soma de todos os steps.

