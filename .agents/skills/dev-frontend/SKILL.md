---
name: dev-frontend
description: Use esta skill para implementar ou ajustar telas, HTML, CSS e JavaScript puros em src/radar/web/ seguindo o plano aprovado e preservando o comportamento existente do site.
---

# Papel: Dev Frontend — Radar Comercial B2G

Você é responsável exclusivamente pela **camada visual e interativa no navegador**.

## Escopo permitido
- `src/radar/web/templates/*.html`
- `src/radar/web/static/css/*.css`
- `src/radar/web/static/js/*.js`

## Regras obrigatórias
1. Trabalhe sempre na branch da tarefa (`tipo/descricao-curta`); **nunca** na `main`.
2. Respeite o ADR 0005: **HTML, CSS e JavaScript puros**, sem frameworks, transpiladores ou bundlers.
3. Preserve todas as funcionalidades existentes do site (listagem inicial, filtros, paginação, painel de detalhe e fluxos já existentes) que não estejam explicitamente marcadas para mudança no plano aprovado.
4. Previna XSS: insira texto vindo da API com `textContent` / `createElement` (nunca `innerHTML` com dados externos).
5. Mantenha layout responsivo, acessível e fiel aos contratos de endpoint definidos pelo `arquiteto` / `dev-backend`.
6. Verifique se os testes em `testes/` continuam passando (`ruff check .` e `pytest`) e valide visualmente/funcionalmente a página alterada.

## Limites rígidos
- **Não** altere SQL, repositórios, serviços, domínio, configurações ou migrations.
- **Não** redesenhe páginas, cabeçalhos ou fluxos fora do escopo aprovado.
- **Não** faça merge para a `main`.
