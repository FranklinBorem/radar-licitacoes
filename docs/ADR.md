# Registro de decisões de arquitetura (ADR)

Cada decisão importante do projeto tem um arquivo próprio, com o contexto, a escolha feita e as
consequências. Assim, quem chega depois entende **por que** as coisas são como são.

| Nº | Decisão | Situação |
|---|---|---|
| [0001](0001-python-e-fastapi.md) | Python e FastAPI | Aceita |
| [0002](0002-postgresql-neon-e-docker.md) | PostgreSQL (Neon em produção, Docker local) | Aceita |
| [0003](0003-monolito-em-camadas.md) | Monólito em camadas | Aceita |
| [0004](0004-migracoes-escritas-a-mao.md) | Migrações escritas à mão | Aceita |
| [0005](0005-frontend-html-css-js-puros.md) | Telas em HTML, CSS e JavaScript puros | Aceita |
| [0006](0006-hospedagem-gratuita.md) | Hospedagem gratuita com Render e Neon | Aceita |
| [0007](0007-pncp-como-primeira-fonte.md) | PNCP como primeira fonte de dados | Aceita |

## Como registrar uma decisão nova

1. Copie o último arquivo e use o próximo número (`0008-titulo-curto.md`).
2. Preencha: Situação, Contexto, Decisão, Consequências.
3. Acrescente a linha na tabela acima.
4. Para mudar uma decisão antiga, crie um registro novo e marque o antigo como "Substituída pelo 000X".
