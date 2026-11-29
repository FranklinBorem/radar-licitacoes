# 0007 — PNCP como primeira fonte de dados

**Situação:** Aceita · **Data:** 2026-11-28

## Contexto
O Portal Nacional de Contratações Públicas (PNCP) reúne contratações de órgãos de todo o
país e tem API pública. Outras fontes (Compras.gov.br, Portal da Transparência, IBGE, Receita
Federal) ficam para depois.

## Decisão
Começar apenas pelo PNCP, estudando primeiro uma amostra real (`amostra/`) antes de fechar
o modelo de dados.

## Consequências
- O modelo de dados segue a estrutura do PNCP.
- O acesso à fonte fica isolado em `infra/pncp.py`, o que facilita incluir novas fontes.
- Mudanças na API do PNCP afetam a importação e precisam de monitoramento.
