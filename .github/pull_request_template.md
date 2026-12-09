## Resumo — O que mudou e por quê

<!-- Descreva objetivamente o problema resolvido ou a funcionalidade entregue. -->

## Escopo e agentes envolvidos

- **Branch:** `tipo/descricao-curta`
- **Camadas afetadas:** (ex.: `web/templates`, `servicos`, `repositorios`, `docs`)
- **Agentes executados:**
  - [ ] Demanda (escopo e critérios de aceite)
  - [ ] Arquiteto (plano aprovado pelo usuário)
  - [ ] Dev Backend / Dev Frontend (implementação isolada)
  - [ ] QA (veredito: **APROVADO**)
  - [ ] Documentação (CHANGELOG, guias e PR)

## Como testar

<!-- Liste comandos exatos e passos de verificação manual/visual no navegador, se aplicável. -->

```powershell
ruff check .
pytest
```

## Lista de conferência (Definição de Pronto)

- [ ] Alterações restritas ao plano aprovado (sem mudanças acidentais em telas/rotas existentes)
- [ ] Testes novos ou ajustados e passando (`pytest`)
- [ ] `ruff check .` sem erros
- [ ] Arquitetura em camadas e ADRs (`docs/decisoes/`) respeitados
- [ ] LGPD e segurança verificadas (sem CPF persistido/exposto, sem segredos, SQL parametrizado)
- [ ] `CHANGELOG.md` atualizado em `[Não lançado]`
- [ ] `README.md`, `docs/arquitetura.md` ou `.env.example` atualizados (quando aplicável)
- [ ] Migração testada com `alembic upgrade head` e `alembic downgrade -1` (se houver)
