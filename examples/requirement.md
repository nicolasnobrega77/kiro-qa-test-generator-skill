# Requisito sintético

Usuários autenticados podem filtrar pedidos por período e status.

## Critérios confirmados

- data inicial e final são opcionais;
- quando ambas forem informadas, a inicial não pode superar a final;
- é possível selecionar mais de um status;
- o resultado combina período e status usando interseção;
- usuário sem permissão de consulta recebe o erro definido pelo contrato da API;
- o filtro deve responder em até dois segundos com até dez mil pedidos no ambiente de teste.

## Informações ainda ausentes

- navegadores suportados;
- limites máximos do intervalo;
- contrato exato da resposta de erro;
- comportamento de timezone na fronteira do dia.

