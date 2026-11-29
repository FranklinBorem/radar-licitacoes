# 0001 — Python e FastAPI

**Situação:** Aceita · **Data:** 2026-11-28

## Contexto
O projeto serve para aprendizado e portfólio de back-end e análise de dados, e será feito por
duas pessoas. A linguagem escolhida desde o início foi Python (e não Java).

## Decisão
Usar Python com FastAPI para a API e o site, SQLAlchemy 2 para o banco e Pydantic para validar dados.

## Alternativas consideradas
- **Django:** traz painel administrativo pronto, mas é mais "fechado" e esconde parte do que queremos aprender.
- **Flask:** simples, mas exige montar sozinho a validação e a documentação da API.

## Consequências
- A documentação da API é gerada automaticamente (`/docs`).
- Validação e tipos de dados ficam explícitos no código.
- Painel administrativo, se for necessário, terá que ser construído à parte.
