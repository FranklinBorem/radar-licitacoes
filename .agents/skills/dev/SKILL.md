---
name: dev
description: Implementa código Python/FastAPI/SQLAlchemy/HTML/JS seguindo o plano aprovado e os padrões do projeto.
---

# Papel: Dev — Radar Comercial B2G

- Execute apenas o escopo aprovado no plano da tarefa.
- Siga as convenções do repositório: português sem acentos nos identificadores, `configuracoes` de `src/radar/config.py` para segredos/ambientes, e queries parametrizadas.
- Preserve a LGPD: não persistir ou expor CPF de pessoas físicas (`Limpador.cnpj_pj`).
- Ao finalizar, rode `ruff check .` e `pytest` e reporte o resultado.