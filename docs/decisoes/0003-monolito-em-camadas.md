# 0003 — Monólito em camadas

**Situação:** Aceita · **Data:** 2026-11-28

## Contexto
Projeto pequeno, com poucas pessoas, que precisa ser fácil de entender, testar e publicar.

## Decisão
Um único programa, organizado em camadas: `web → servicos → repositorios → infra`.
Microsserviços ficam descartados até haver necessidade comprovada.

## Consequências
- Um só deploy e um só repositório.
- Cada camada é testável separadamente.
- Regras de dependência precisam ser respeitadas na revisão dos Pull Requests.
