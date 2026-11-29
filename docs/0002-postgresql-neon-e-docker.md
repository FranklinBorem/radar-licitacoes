# 0002 — PostgreSQL (Neon em produção, Docker local)

**Situação:** Aceita · **Data:** 2026-11-28

## Contexto
Os dados de compras públicas são relacionais (compra, itens, resultados, fornecedores) e
precisam de busca e filtros. Não há orçamento para hospedagem paga.

## Decisão
Usar PostgreSQL. No computador, ele roda em Docker (`docker-compose.yml`, porta 5433).
Em produção, usa o plano gratuito do Neon. A conexão vem da variável `DATABASE_URL`.

## Consequências
- Mesmo tipo de banco em todos os ambientes, sem surpresas ao publicar.
- Endereço do banco no formato `postgresql+psycopg://...` (driver psycopg 3).
- O plano gratuito do Neon tem limites que devem ser conferidos no site oficial.
