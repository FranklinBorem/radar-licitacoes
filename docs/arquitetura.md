# Arquitetura

## Visão geral

O Radar é um **monólito em camadas**: um único programa Python, dividido em pastas com
responsabilidades separadas. Cada camada só conversa com a camada logo abaixo.

```mermaid
flowchart TD
    N[Navegador<br/>HTML, CSS e JavaScript] --> W[web<br/>rotas e templates]
    W --> S[servicos<br/>regras de negócio]
    W --> R[repositorios<br/>consultas ao banco]
    S --> R
    S --> P[infra/pncp<br/>acesso ao PNCP]
    R --> B[(PostgreSQL<br/>Neon em produção)]
    P --> E[API do PNCP]
```

## Camadas

| Pasta | Responsabilidade |
|---|---|
| `src/radar/web/` | Recebe pedidos do navegador, chama as camadas de baixo e devolve JSON ou HTML. Contém `app.py` (cria a aplicação), `rotas.py`, `templates/` e `static/`. |
| `src/radar/servicos/` | Regras de negócio: importação dos dados e limpeza/padronização (`importacao.py`, `limpador.py`). |
| `src/radar/repositorios/` | Único lugar que escreve e lê SQL/ORM: `contratacoes.py` (pesquisa) e `importacao.py` (gravação). |
| `src/radar/infra/` | Detalhes técnicos: conexão com o banco (`banco.py`) e acesso à API do PNCP (`pncp.py`). |
| `src/radar/config.py` | Lê as configurações do `.env` ou de variáveis de ambiente. |
| `src/radar/dominio/` | Reservada para as entidades de negócio. |
| `src/radar/analise/` | Reservada para análise de dados e correspondência de produtos. |

**Regra de dependência:** `web → servicos → repositorios → infra`. A camada web nunca fala
direto com o banco, e os repositórios nunca conhecem a web.
Por que assim: trocar o banco, a fonte de dados ou a tela afeta uma camada só, e cada camada
pode ser testada isoladamente.

## Fluxo de dados

1. **Coleta:** `infra/pncp.py` consulta a API pública do PNCP.
2. **Tratamento:** `servicos/limpador.py` padroniza os campos e `servicos/importacao.py` coordena o processo.
3. **Gravação:** `repositorios/importacao.py` grava no PostgreSQL.
4. **Consulta:** `repositorios/contratacoes.py` pesquisa e pagina os dados.
5. **Entrega:** `web/rotas.py` expõe os dados em `/api/contratacoes` e na tela inicial.

## Endereços da API

| Método | Caminho | Função |
|---|---|---|
| GET | `/` | Página inicial com a lista de contratações |
| GET | `/saude` | Confere se o sistema está no ar |
| GET | `/api/contratacoes` | Pesquisa. Parâmetros: `texto`, `municipio`, `modalidade`, `abertas`, `pagina` |
| GET | `/api/contratacoes/detalhe` | Detalhe de uma compra. Parâmetro: `numero` (o número do PNCP tem "/", por isso vai como parâmetro) |

A documentação interativa fica em `/docs`.

## Banco de dados

Tabelas principais: `unidade_compradora`, `contratacao`, `item_contratacao`,
`resultado_item` e `fornecedor`. A definição completa está em
`migrations/versions/0001_tabelas_iniciais.py`. As mudanças são feitas por migrações
(veja [ADR 0004](decisoes/0004-migracoes-escritas-a-mao.md)).

## Ambientes

| Ambiente | Banco | Site |
|---|---|---|
| Local | PostgreSQL em Docker (porta 5434) | `uvicorn` no computador |
| Produção | Neon | Render |

A única diferença entre eles é a variável `DATABASE_URL`.

## Qualidade

- **Testes:** `pytest`, na pasta `testes/` (limpeza de dados e rotas web).
- **Estilo:** `ruff`.
- **Automação:** GitHub Actions (`.github/workflows/ci.yml`) roda testes e verificação a cada alteração.

## Segurança

- Segredos só em variáveis de ambiente; `.env` fora do Git.
- Dados do projeto são públicos (PNCP). Dados de usuários, quando existirem, serão guardados
  com senha protegida por hash (senha embaralhada que não pode ser desfeita).

## Evolução prevista

Login de usuários, favoritos, alertas por e-mail, coleta automática e correspondência entre
produtos de um catálogo e itens públicos. O planejamento completo está nos documentos de
estratégia do projeto.
