# Conceitos fundamentais

## Operação

 `socket: Cria um endpoint de comunicacao`

 `bind(): Associa o socket a um endereço e porta`

 `listen(): Coloca o socket em modo escuta`

 `accept(): Aceita uma conexão de cliente`

 Uma observaçáo: accept() é bloqueado nessa primeira implementação. Isso significa que a execução
 fica aguardando uma conexão.
