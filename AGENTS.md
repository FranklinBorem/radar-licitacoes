# Regras do Workspace — Radar Comercial B2G

Este arquivo define as regras obrigatórias para qualquer agente atuando neste repositório.
A documentação completa do fluxo está em [docs/fluxo-agentes.md](docs/fluxo-agentes.md).

## 1. Regra inviolável de Git e Pull Request

- **Nunca altere ou faça commit diretamente na branch `main`.**
- Toda tarefa começa atualizando `main` e criando uma branch no padrão `tipo/descricao-curta`
  (ex.: `feat/filtro-orgao`, `fix/listagem-abertas`, `docs/fluxo-agentes`, `chore/ci-ajuste`).
- **Nada é integrado à `main` sem Pull Request** aberto no GitHub, com checks verdes
  (`ruff check .` e `pytest`), template preenchido (`.github/pull_request_template.md`) e
  aprovação humana.
- **Sempre que solicitar ao usuário a abertura de um Pull Request, entregue obrigatoriamente:**
  1. O link para abrir o PR no GitHub;
  2. O **título sugerido** do PR (Conventional Commits);
  3. O **texto completo em Markdown pronto para colar no PR**, preenchendo integralmente
     `.github/pull_request_template.md` com o resumo técnico, escopo, arquivos alterados,
     passos de teste e lista de conferência verificada.
- Commits seguem o padrão [Conventional Commits](https://www.conventionalcommits.org/pt-br/)
  em português (`tipo(escopo): descrição curta no imperativo`).

## 2. Proteção contra alterações fora do escopo

- Só modifique arquivos previstos no plano aprovado pelo usuário.
- **Proteção ao site existente:** nunca altere layout, CSS, templates HTML ou JS de telas
  que não fazem parte da solicitação atual. Qualquer mudança visual ou em rotas públicas
  exige escopo explícito e validação funcional antes do PR.
- Não execute refatorações oportunistas em código alheio à tarefa.

## 3. Fluxo de trabalho por agentes especializados

Cada agente possui uma única responsabilidade e não invade o papel do outro. Em tarefas
multi-etapa, o coordenador deve delegar cada etapa ao especialista correspondente
(via `invoke_subagent` ou seguindo estritamente a skill da etapa):

1. **Demanda (`demanda`)**: transforma o pedido em escopo fechado, critérios de aceite
   testáveis, lista do que está **fora do escopo** e riscos de regressão.
2. **Arquiteto (`arquiteto`)**: define desenho técnico, camadas afetadas, contratos de dados,
   migrations manuais e ADRs. **Obrigatório apresentar o plano ao usuário e obter aprovação
   explícita antes de qualquer código ser editado.**
3. **Implementação separada por camada**:
   - **Backend & Dados (`dev-backend`)**: Python, FastAPI (API/sessão/serviços),
     `repositorios/`, `dominio/`, `infra/`, `migrations/`, `scripts/` e testes de backend.
     Não altera CSS/JS/HTML visual.
   - **Frontend & UI (`dev-frontend`)**: `src/radar/web/templates/`, `static/css/` e
     `static/js/` em HTML, CSS e JS puros (ADR 0005). Não altera SQL, serviços ou backend.
4. **QA (`qa`)**: audita o `git diff main...HEAD`, aderência ao plano, camadas, segurança/LGPD,
   `ruff check .`, `pytest` e verificação do site. Emite **APROVADO** ou **AJUSTES NECESSÁRIOS**.
5. **Documentação & PR (`documentacao`)**: atualiza `CHANGELOG.md`, `README.md`, `docs/` e
   `.env.example` quando aplicável, prepara o texto do Pull Request com
   `.github/pull_request_template.md` e envia a branch para revisão humana.

## 4. Padrões técnicos e segurança do projeto

- Arquitetura em camadas: `web` -> `servicos` -> `repositorios` -> `infra`, com entidades em
  `src/radar/dominio/` e análises em `src/radar/analise/` (veja `docs/arquitetura.md`).
- Nomes de arquivos, classes, funções, variáveis e rotas em **português sem acentos**.
- Segredos e variáveis de ambiente sempre via `configuracoes` em `src/radar/config.py`;
  `.env` nunca vai para o Git.
- Queries SQL sempre parametrizadas (`text(...)` com `:parametro` ou ORM).
- **LGPD:** nunca persistir ou expor CPF de pessoas físicas (`Limpador.cnpj_pj`).
- **Migrações Alembic:** sempre escritas à mão em `migrations/versions/` (ADR 0004), nunca
  com `--autogenerate`.
- **Frontend:** HTML, CSS e JavaScript puros, sem frameworks ou bundlers (ADR 0005).
