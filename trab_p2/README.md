README.md (resumo das instruções)

Copie .env.example para .env e ajuste se quiser.

Suba tudo: docker-compose up --build.

Endpoints disponíveis:

POST /corridas → publica evento (corpo conforme Corrida model)

GET /corridas → lista corridas salvas no MongoDB

GET /corridas/{forma_pagamento} → filtra por forma de pagamento

GET /saldo/{motorista} → retorna saldo do motorista no Redis