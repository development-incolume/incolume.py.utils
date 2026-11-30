# AGENTS.md — regras do projeto

Regras para qualquer agente, pessoa ou IDE que trabalhe neste repositório.
Valem sobre preferências locais. Produto e arquitetura estão em
[`docs/analysis_artifacts/`](docs/analysis_artifacts/). Regras comuns ao perfil
estão em `C:/Users/ricardobn/projetos/aia/AGENTS.md` e não são duplicadas aqui.
Procedimentos operacionais estão em [`skills/`](skills/); consulte o skill
aplicável antes de executar.

## Antes de qualquer ação

1. Li este arquivo por inteiro nesta sessão; se mudou, reli.
2. Sei qual issue/AC atendo e qual teste o prova.
3. Sei em qual branch e worktree estou; ambos derivam de `dev`.
4. Identidade local do worktree: `Britodfbr <brito@incolume.com.br>` (`Author:`);
   agente como `Co-authored-by`.
5. Nenhuma dependência nova sem "aprovado" do usuário.

## Escopo

- Pacote de utilidades Python `incolume.py.utils`, namespace `incolume.py.utils`.
- Módulos em `incolume/py/utils/`: `cli`, `cpf`, `decorators`, `files`,
  `numerical`, `tools`, `url`, `notebooks`.
- Foco: ferramentas reutilizáveis; mudanças de API pública exigem issue.

## Estrutura

- Pacote importável em `incolume/py/utils/`. Não mover para `src/`.
- Testes em `tests/`. Artefatos em `docs/analysis_artifacts/`.
- Worktrees em `wt/<#issue>-<slug>`.

## Toolchain

- Python `>=3.11,<4`.
- `uv` para ambiente/dependências: `uv sync`; `pyproject.toml` e `uv.lock`
  versionados.
- Testes: `pytest`. Qualidade: `ruff`, `mypy`, `ty`.

## Dependências

- Nenhuma biblioteca sem aprovação explícita do usuário. Detalhe:
  [`skills/aprovar-dependencia`](skills/aprovar-dependencia/SKILL.md).

## Identidade e autoria

- `Author:` `Britodfbr <brito@incolume.com.br>`.
- `Co-authored-by: OpenBot <335604065+openbotgit[bot]@users.noreply.github.com>`
  em todo commit de agente OpenBot. Detalhe:
  [`skills/montar-commit`](skills/montar-commit/SKILL.md).

## Git e entrega

- Toda alteração tem issue aberta antes do trabalho; encerrada ao final. Detalhe:
  [`skills/abrir-e-fechar-issue`](skills/abrir-e-fechar-issue/SKILL.md).
- Branch derivado de `dev`, worktree, AC. Detalhe:
  [`skills/criar-worktree-issue`](skills/criar-worktree-issue/SKILL.md).
- `dev` é a branch de integração; `main` só recebe escopo fechado. PR apenas para
  `main`/`master`; demais merges locais. Detalhe:
  [`skills/fluxo-pr-vs-merge-local`](skills/fluxo-pr-vs-merge-local/SKILL.md).
- Merge `--no-ff`, sempre com rebase em `dev` antes. Detalhe:
  [`skills/merge-no-ff-com-rebase`](skills/merge-no-ff-com-rebase/SKILL.md).
- Remover worktree após merge e `git worktree prune`.

## Versionamento

- Semver. Versão em `pyproject.toml`, só via `uv version`. Detalhe:
  [`skills/versionamento-uv`](skills/versionamento-uv/SKILL.md).
- CHANGELOG gerado por `incolume.py.changelog`, nunca à mão. Detalhe:
  [`skills/gerar-changelog`](skills/gerar-changelog/SKILL.md).

## Commits

- Conventional Commits 1.0.0, um AC por commit atômico. Detalhe:
  [`skills/montar-commit`](skills/montar-commit/SKILL.md).

## Qualidade

- QA canônica com `ruff`, `mypy`, `ty`, `pytest`. Detalhe:
  [`skills/qa-canonica`](skills/qa-canonica/SKILL.md).
- TDD vermelho-verde-refatorar. Detalhe:
  [`skills/tdd-ciclo`](skills/tdd-ciclo/SKILL.md).

## Subdemandas e versionamento

- Uma tarefa = uma issue; subdemandas viram sub-issues.
- Cada tarefa concluída aplica versionamento (`uv version --bump alpha`).

## Skills

- Skills reutilizáveis estão em `skills/` (um diretório por skill, com `SKILL.md`).
- Consulte o skill aplicável antes de executar a tarefa correspondente.

## Mapeamento regra → skill

| Regra | Skill |
|---|---|
| Ler AGENTS.md antes de agir | `skills/ler-agents-repo` |
| Issue e rastreabilidade | `skills/abrir-e-fechar-issue` |
| Branch e worktree | `skills/criar-worktree-issue` |
| Aprovar dependência | `skills/aprovar-dependencia` |
| TDD | `skills/tdd-ciclo` |
| QA canônica | `skills/qa-canonica` |
| Commit | `skills/montar-commit` |
| Merge --no-ff com rebase | `skills/merge-no-ff-com-rebase` |
| PR vs merge local | `skills/fluxo-pr-vs-merge-local` |
| Versionamento | `skills/versionamento-uv` |
| Changelog | `skills/gerar-changelog` |
| Entrevistar antes de SPEC | `skills/entrevistar-antes-de-spec` |
| Relatar estado | `skills/relatar-estado` |
| Redigir resposta | `skills/redigir-resposta` |

## Segurança

- Nenhum segredo no código, log ou commit.
