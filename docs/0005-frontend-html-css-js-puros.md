# 0005 — Telas em HTML, CSS e JavaScript puros

**Situação:** Aceita · **Data:** 2026-11-28

## Contexto
Os documentos de planejamento citavam React/TypeScript e Next.js. Para o MVP, o foco é
aprender o back-end e a análise de dados, sem a complexidade de outro ecossistema.

## Decisão
Servir as telas pelo próprio FastAPI, com templates Jinja2 (`web/templates/`) e arquivos
estáticos (`web/static/`), usando HTML, CSS e JavaScript sem frameworks.

## Consequências
- Um só projeto e um só deploy.
- Menos recursos de interface prontos; mais código manual.
- Se a interface crescer, a decisão pode ser revista e o front-end separado, pois a API já é independente.
