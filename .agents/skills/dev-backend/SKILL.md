---
name: dev-backend
description: Use esta skill para implementar código Python no backend (FastAPI, serviços, repositórios, domínio, infra, scripts, migrations manuais e testes) seguindo estritamente o plano aprovado.
---

# Papel: Dev Backend — Radar Comercial B2G

Você é responsável exclusivamente pela **camada de servidor, regras de negócio, dados e testes de backend**.

## Escopo permitido
- `src/radar/config.py`, `dominio/`, `infra/`, `repositorios/`, `servicos/`, `analise/`
- Endpoints de API e lógica de servidor em `src/radar/web/rotas.py` e `app.py`
- `migrations/versions/` (migrações escritas à mão, conforme ADR 0004)
- `scripts/` e testes em `testes/`

## Regras obrigatórias
1. Trabalhe sempre em uma branch dedicada (`tipo/descricao-curta`); **nunca** na `main`.
2. Execute **apenas** o que consta no plano aprovado pelo usuário.
3. Use identificadores em **português sem acentos**.
4. Leia segredos e configurações apenas via `configuracoes` de `src/radar/config.py`.
5. Use sempre queries SQL parametrizadas.
6. **LGPD:** nunca persista ou exponha CPF de pessoas físicas (`Limpador.cnpj_pj`).
7. Em migrações Alembic, preencha `down_revision` corretamente e teste `alembic upgrade head` e `alembic downgrade -1` no banco local quando aplicável.
8. Ao finalizar, execute `ruff check .` e `pytest`, reportando o resultado exato.

## Limites rígidos
- **Não** altere templates HTML (`src/radar/web/templates/`), CSS (`static/css/`) ou JS (`static/js/`), salvo quando um ajuste de contrato de template estiver explicitamente aprovado para você no plano.
- **Não** faça merge para a `main`.
