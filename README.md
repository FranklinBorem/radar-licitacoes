# Radar Comercial B2G

Plataforma de inteligência comercial com dados públicos de compras governamentais.
Ajuda empresas a descobrir **onde, quanto e de quem** os órgãos públicos compram,
indo além de um simples buscador de editais.

> **Status:** em desenvolvimento (Etapa 1 — MVP). Projeto de aprendizado e portfólio.

## O que já funciona

- Coleta e importação de contratações do [PNCP](https://www.gov.br/pncp/pt-br) (Portal Nacional de Contratações Públicas).
- Limpeza e padronização dos dados importados.
- Pesquisa de contratações por texto, município, modalidade e situação (abertas), com paginação.
- Tela web com a lista de contratações e o detalhe de cada compra.
- Testes automatizados e verificação de código a cada alteração (GitHub Actions).
- Publicação gratuita: site no Render e banco no Neon.

## Tecnologias

| Parte | Tecnologia |
|---|---|
| Linguagem | Python |
| API e site | FastAPI + Jinja2 |
| Banco de dados | PostgreSQL (Neon em produção, Docker no computador) |
| Acesso ao banco | SQLAlchemy 2 + psycopg 3 |
| Mudanças no banco | Alembic (migrações) |
| Configuração | pydantic-settings (`.env` ou variáveis de ambiente) |
| Telas | HTML, CSS e JavaScript puros |
| Qualidade | pytest, ruff, GitHub Actions |

## Como rodar no seu computador

Pré-requisitos: Python, Docker e Git.

```powershell
# 1. Baixar o projeto e criar o ambiente virtual
git clone https://github.com/FranklinBorem/radar-licitacoes.git
cd radar-licitacoes
python -m venv .venv
.venv\Scripts\Activate.ps1          # Linux/Mac: source .venv/bin/activate
pip install -e ".[dev]"

# 2. Criar o arquivo de configuração local
Copy-Item .env.example .env         # Linux/Mac: cp .env.example .env

# 3. Subir o banco e criar as tabelas
docker compose up -d
alembic upgrade head

# 4. Importar dados do PNCP (padrão: compras de ontem, até 20 por modalidade)
python scripts/importar.py
# ou escolhendo o dia e o limite por modalidade:
python scripts/importar.py 2026-11-25 50

# 5. Iniciar o site
uvicorn radar.web.app:app --app-dir src --reload
```

O site abre em `http://127.0.0.1:8000` e a documentação automática da API em
`http://127.0.0.1:8000/docs`.

### Testes e qualidade

```powershell
pytest            # testes automatizados
ruff check .      # verificação de estilo e erros comuns
```

## Estrutura do projeto

```
src/radar/
├── config.py          configurações lidas do .env
├── infra/             banco de dados e acesso ao PNCP
├── repositorios/      consultas e gravações no banco
├── servicos/          regras de negócio (importação, limpeza)
├── web/               rotas, templates e arquivos estáticos
├── dominio/           (reservado) entidades de negócio
└── analise/           (reservado) análise de dados
migrations/            migrações do Alembic
scripts/               scripts de coleta e importação
testes/                testes automatizados
docs/                  arquitetura e registro de decisões
```

Detalhes em [docs/arquitetura.md](docs/arquitetura.md).

## Publicação (Render + Neon)

- **Banco:** projeto no [Neon](https://neon.com). A variável `DATABASE_URL` deve começar com `postgresql+psycopg://`.
- **Site:** Web Service no [Render](https://render.com) ligado a este repositório.

  - Start Command: `uvicorn radar.web.app:app --app-dir src --host 0.0.0.0 --port $PORT`
  - Variáveis de ambiente: `DATABASE_URL`, `AMBIENTE=producao` e `SECRET_KEY`
    (chave própria, gerada com `python -c "import secrets; print(secrets.token_hex(32))"`)
- **Tabelas no Neon:** com `DATABASE_URL` apontando para o Neon, rodar `alembic upgrade head` uma vez.

> No plano gratuito do Render o site "dorme" após alguns minutos sem acesso e leva cerca de
> 1 minuto para acordar. O disco também é apagado a cada deploy; todo dado fica no banco.

## Documentação

- [Regras de trabalho e agentes (AGENTS.md)](AGENTS.md)
- [Fluxo multiagente e Pull Requests](docs/fluxo-agentes.md)
- [Arquitetura](docs/arquitetura.md)
- [Registro de decisões](docs/decisoes/README.md)
- [Histórico de mudanças](CHANGELOG.md)
- [Como contribuir](CONTRIBUTING.md)

## Licença

A definir.
