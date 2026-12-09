# 0004 — Migrações escritas à mão

**Situação:** Aceita · **Data:** 2026-11-28

## Contexto
As tabelas foram criadas por uma migração do Alembic (`0001_tabelas_iniciais`) e a classe
`Base` (em `infra/banco.py`) **não tem modelos ligados a ela**.

## Decisão
Escrever as migrações manualmente. **Não usar** `alembic revision --autogenerate`.

## Por quê
O autogenerate compara o banco com os modelos declarados. Com a `Base` vazia, ele concluiria
que as tabelas existentes devem ser apagadas e geraria uma migração destrutiva.

## Consequências
- Cada mudança no banco exige escrever `upgrade` e `downgrade`.
- Migrações são numeradas em sequência e testadas localmente antes do Pull Request.
- Se os modelos do SQLAlchemy forem declarados no futuro, esta decisão deve ser revista.
