# Arquitetura

## Visão geral

O Radar é um **monólito em camadas**: um único programa Python, dividido em pastas com
responsabilidades separadas. Cada camada só conversa com a camada logo abaixo.

```mermaid
flowchart TD
    N[Navegador<br/>HTML, CSS e JavaScript] --> W[web<br/>rotas e templates]
    W --> R[repositorios<br/>consultas ao banco]
    I[scripts/importar.py] --> S[servicos<br/>importação e limpeza]
    S --> P[infra/pncp<br/>acesso ao PNCP]
    S --> R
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

**Regra de dependência:** cada camada só chama a de baixo. Consultas simples vão direto
da `web` para os `repositorios`; regras de negócio (importação, e no futuro login) ficam em
`servicos`. Os `repositorios` nunca conhecem a web.

## Fluxo de dados

1. **Coleta:** `scripts/importar.py` pede ao `ServicoImportacao` as compras de um dia.
   O `infra/pncp.py` consulta a API do PNCP (só Minas Gerais, modalidades Pregão Eletrônico
   e Dispensa), com novas tentativas quando o PNCP falha.
2. **Tratamento:** `servicos/limpador.py` padroniza os campos: tira HTML dos textos,
   guarda só dígitos do CNPJ e descarta CPF de pessoa física (por causa da LGPD).
3. **Gravação:** cada compra é gravada inteira ou nada, numa única transação. Se uma
   falhar, as outras continuam. A resposta original do PNCP fica guardada na coluna
   `dados_brutos`, para auditoria e reprocessamento.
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
Tabelas principais: `orgao`, `unidade_compradora`, `contratacao`, `item_contratacao`,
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
