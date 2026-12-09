# Como contribuir

Este guia vale para todas as pessoas e agentes de IA que trabalham no projeto. O objetivo é
manter o histórico limpo, o código revisado, tudo documentado e a `main` sempre funcionando.

Consulte também as regras operacionais em [AGENTS.md](AGENTS.md) e o fluxo detalhado por
papéis em [docs/fluxo-agentes.md](docs/fluxo-agentes.md).

## 1. Preparar o ambiente

Siga a seção "Como rodar no seu computador" do [README](README.md).

## 2. Fluxo de trabalho

1. Atualize a `main`: `git switch main` e `git pull`.
2. Crie uma branch para a tarefa: `git switch -c feat/cadastro-usuario`.
3. Faça alterações pequenas e commits frequentes.
4. Rode `pytest` e `ruff check .` antes de enviar.
5. Envie a branch (`git push -u origin nome-da-branch`) e abra um **Pull Request** (pedido de revisão) no GitHub.
6. A outra pessoa revisa. Com a revisão aprovada e as verificações automáticas verdes, o código é juntado à `main`.

**Nunca faça commit direto na `main`.**

### Nomes de branch

`tipo/descricao-curta`, em minúsculas e com hífens:

- `feat/login-usuario`
- `fix/paginacao-vazia`
- `docs/readme`

## 3. Mensagens de commit

Padrão [Conventional Commits](https://www.conventionalcommits.org/pt-br/):

```
tipo(escopo opcional): descrição curta no imperativo
```

| Tipo | Quando usar |
|---|---|
| `feat` | nova funcionalidade |
| `fix` | correção de erro |
| `docs` | só documentação |
| `test` | criação ou ajuste de testes |
| `refactor` | reorganização sem mudar o comportamento |
| `chore` | tarefas de manutenção (dependências, configuração) |
| `ci` | automações do GitHub Actions |

Exemplos:

```
feat(login): adiciona cadastro de usuário com senha protegida
fix(pesquisa): corrige página vazia quando não há resultados
docs: atualiza README com passos de deploy
```

Regras: um assunto por commit; descrição de até ~70 caracteres; sem ponto final.

## 4. Pull Requests

- Pequenos e com um objetivo só.
- Descrevam **o que mudou e por quê**, e como testar.
- Preencham a lista do modelo de Pull Request.
- Quem abriu o PR responde aos comentários; quem revisa aprova ou pede ajustes.
- Preferir "Squash and merge" para manter a `main` com um commit por tarefa.

## 5. Testes e qualidade

- Todo código novo vem com testes (`testes/`, arquivos `test_*.py`).
- Correção de erro começa com um teste que reproduz o problema.
- `pytest` e `ruff check .` precisam passar. O GitHub Actions roda os dois em cada Pull Request.
- Código comentado onde a intenção não é óbvia: comente o **porquê**, não o óbvio.

## 6. Banco de dados e migrações

- Mudanças no banco são feitas com migrações do Alembic, em `migrations/versions/`.
- As migrações são escritas **à mão**. Não use `alembic revision --autogenerate`
  (veja [ADR 0004](docs/decisoes/0004-migracoes-escritas-a-mao.md)).
- Nomeie em sequência (`0003_descricao.py`) e preencha `down_revision` com a migração anterior.
- Nunca edite uma migração já aplicada em produção; crie uma nova.
- Teste `alembic upgrade head` e `alembic downgrade -1` no banco local antes do PR.

## 7. Segredos

- Senhas, chaves e endereços de banco **nunca** vão para o GitHub.
- Use `.env` (já ignorado pelo Git) e variáveis de ambiente no Render.
- Ao criar uma variável nova, acrescente-a ao `.env.example` com um valor de exemplo.
- Se um segredo vazar, troque-o imediatamente.

## 8. Documentação

- Funcionalidade pronta entra no [CHANGELOG](CHANGELOG.md), na seção "Não lançado", no mesmo Pull Request.
- Decisão de arquitetura relevante vira um registro em `docs/decisoes/`.
- Mudou algo que afeta como rodar o projeto? Atualize o README.

## 9. Definição de "pronto"

- [ ] Funciona e foi testado manualmente
- [ ] Testes automatizados criados e passando
- [ ] `ruff check .` sem erros
- [ ] Código comentado onde necessário
- [ ] CHANGELOG, README e `.env.example` atualizados quando for o caso
- [ ] Pull Request revisado e aprovado
