# Fluxo de Trabalho Multiagente e Governança de Pull Requests

Este documento define como as alterações no **Radar Comercial B2G** são planejadas,
implementadas, revisadas, documentadas e integradas à branch `main`.

## Por que este fluxo existe

- **Zero surpresas no site:** nenhuma tela, rota ou estilo visual é alterado sem estar
  explicitamente previsto no escopo aprovado.
- **Responsabilidade única:** cada agente cuida de uma única camada ou etapa, evitando
  mudanças misturadas difíceis de revisar.
- **Proteção da `main`:** nada entra na `main` por commit direto. Toda integração passa
  por branch dedicada, validação de QA, verificação automática no CI e **Pull Request**.
- **Documentação contínua:** toda entrega atualiza histórico, guias e decisões arquiteturais.

## Pipeline de trabalho

```mermaid
flowchart TD
    U[Pedido do Usuário] --> B[1. Criar branch tipo/descricao a partir da main]
    B --> D[2. Agente Demanda: escopo fechado e critérios de aceite]
    D --> A[3. Agente Arquiteto: plano técnico e contratos]
    A --> P1{Portão 1: Usuário aprova o plano?}
    P1 -- Não --> D
    P1 -- Sim --> BE[4a. Dev Backend: Python, API, DB, migrations, testes]
    P1 -- Sim --> FE[4b. Dev Frontend: HTML, CSS, JS puros]
    BE --> QA[5. Agente QA: auditoria de diff, camadas, LGPD, ruff e pytest]
    FE --> QA
    QA --> P2{Portão 2: QA APROVADO?}
    P2 -- Ajustes necessários --> BE
    P2 -- Ajustes necessários --> FE
    P2 -- Aprovado --> DOC[6. Agente Documentação: CHANGELOG, README, ADRs e texto do PR]
    DOC --> PR[7. Push da branch e abertura de Pull Request]
    PR --> CI[8. GitHub Actions CI + Revisão Humana]
    CI --> M[9. Merge na main via Pull Request]
```

## Papéis e fronteiras rígidas

| Agente | Skill | O que faz | O que **não** pode fazer |
|---|---|---|---|
| **Demanda** | `.agents/skills/demanda/SKILL.md` | Define objetivo, escopo incluído, **fora do escopo**, critérios de aceite e riscos. | Escrever código, editar arquivos de aplicação ou mudar arquitetura. |
| **Arquiteto** | `.agents/skills/arquiteto/SKILL.md` | Desenha contratos entre camadas, lista arquivos afetados, migrations manuais e ADRs. | Alterar código de produção sem aprovação prévia do usuário. |
| **Dev Backend** | `.agents/skills/dev-backend/SKILL.md` | Implementa Python, FastAPI (API/serviços), `repositorios/`, `infra/`, `migrations/` e `testes/`. | Alterar layout HTML/CSS/JS visual ou commitar na `main`. |
| **Dev Frontend** | `.agents/skills/dev-frontend/SKILL.md` | Implementa `templates/`, `static/css/` e `static/js/` em HTML/CSS/JS puros (ADR 0005). | Alterar SQL, regras de negócio, serviços, migrations ou telas fora do escopo. |
| **QA** | `.agents/skills/qa/SKILL.md` | Audita `git diff main...HEAD`, camadas, segurança/LGPD, `ruff check .`, `pytest` e UI. | Editar código por conta própria ou aprovar fora do escopo/com testes falhando. |
| **Documentação** | `.agents/skills/documentacao/SKILL.md` | Atualiza `CHANGELOG.md`, `README.md`, `docs/`, valida commits e monta o Pull Request. | Alterar lógica de aplicação ou integrar na `main` sem Pull Request. |

## Regras de execução para o Coordenador

1. **Sempre começar fora da `main`:** antes de qualquer edição, verificar `git status` e
   criar uma branch a partir da `main` atualizada (`feat/`, `fix/`, `docs/`, `refactor/`,
   `test/`, `chore/`).
2. **Delegar por especialidade:** ao usar subagentes (`invoke_subagent`), passar apenas o
   contexto e os arquivos permitidos para aquele papel, informando explicitamente a skill
   correspondente em `.agents/skills/<papel>/SKILL.md`.
3. **Respeitar o Portão 1 (Aprovação do Plano):** após `demanda` e `arquiteto`, parar e
   apresentar o plano ao usuário antes de chamar `dev-backend` ou `dev-frontend`.
4. **Respeitar o Portão 2 (Aprovação do QA):** nenhum PR é aberto ou dado como pronto sem o
   parecer **APROVADO** do `qa` com `ruff check .` e `pytest` verdes.
5. **Respeitar o Portão 3 (Pull Request):** o trabalho termina enviando a branch para o
   repositório remoto (`git push -u origin <branch>`) e entregando obrigatoriamente ao
   usuário o link do PR, o título sugerido e o texto completo em Markdown (seguindo
   `.github/pull_request_template.md`) pronto para colar na abertura do Pull Request.

## Documentação obrigatória por tipo de entrega

| Mudança realizada | Documentos que devem ser atualizados no mesmo PR |
|---|---|
| Nova funcionalidade (`feat`) | `CHANGELOG.md` (`[Não lançado]`) + `README.md` (se mudar uso/rotas) + `docs/arquitetura.md` (se mudar fluxo/camadas) |
| Correção de bug (`fix`) | `CHANGELOG.md` (`[Não lançado]`) + teste automatizado reproduzindo o erro |
| Mudança estrutural / tecnologia | Novo ADR em `docs/decisoes/` + atualização da tabela em `docs/decisoes/README.md` |
| Nova variável de ambiente | `.env.example` + `README.md` |
| Processo / agentes / CI | `AGENTS.md` + `docs/fluxo-agentes.md` + `CONTRIBUTING.md` + `CHANGELOG.md` |
