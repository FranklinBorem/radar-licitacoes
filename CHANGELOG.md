# Histórico de mudanças

Todas as mudanças relevantes do projeto ficam registradas aqui.
Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).
Atualize este arquivo toda vez que concluir uma funcionalidade.

## [Não lançado]
### Corrigido
- Dependências do deploy passam a vir do `pyproject.toml`; `requirements.txt` removido.

- `SECRET_KEY` agora é lida das configurações; em produção o sistema recusa a chave de desenvolvimento.
- Porta padrão do banco local alinhada com o `docker-compose.yml` (5434).

### Documentação
- Regras globais de workspace (`AGENTS.md`) e guia oficial do fluxo multiagente (`docs/fluxo-agentes.md`).
- Especialização das skills em `.agents/skills/` (`demanda`, `arquiteto`, `dev-backend`, `dev-frontend`, `qa` e `documentacao`) com fronteiras rígidas e portões de aprovação.
- Template de Pull Request (`.github/pull_request_template.md`), `CONTRIBUTING.md` e `README.md` atualizados para exigir PR em toda integração na `main`.
- Registros de decisão movidos para `docs/decisoes/` e links corrigidos.
- Arquitetura revisada com o fluxo real de importação.


### Em andamento
- Cadastro e login de usuários (e-mail e senha).

### Planejado
- Favoritos.
- Alertas por e-mail.
- Coleta automática diária do PNCP.

## [0.1.0] — 2026-11-25

Primeira versão publicada (Render + Neon).

### Adicionado
- Coleta de amostras do PNCP e script para inspecionar os campos recebidos.
- Modelo de dados e migração inicial (`0001_tabelas_iniciais`): unidade compradora,
  contratação, item da contratação, resultado do item e fornecedor.
- Importação dos dados do PNCP para o PostgreSQL, com limpeza e padronização.
- API de pesquisa de contratações (texto, município, modalidade, abertas, paginação) e de detalhe da compra.
- Tela web com a lista de contratações.
- Testes automatizados da limpeza de dados e das rotas web.
- Verificação automática (testes e ruff) no GitHub Actions.
- Publicação: site no Render e banco no Neon.
