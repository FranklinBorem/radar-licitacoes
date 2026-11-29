# 0006 — Hospedagem gratuita com Render e Neon

**Situação:** Aceita · **Data:** 2026-11-28

## Contexto
O projeto não tem orçamento e precisa ser acessível de qualquer lugar (portfólio).

## Decisão
Site no Render (plano gratuito) e banco no Neon (plano gratuito). O banco gratuito do próprio
Render foi descartado porque expira.

## Consequências
- O site "dorme" após alguns minutos sem acesso e leva cerca de 1 minuto para acordar.
- O disco do Render é apagado a cada deploy: nada de dados em arquivos locais.
- A configuração depende só de variáveis de ambiente (`DATABASE_URL`).
- Os limites dos planos gratuitos mudam; confira nos sites oficiais.
