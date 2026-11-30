# AGENTS.md — regras do projeto

Regras para qualquer agente, pessoa ou IDE que trabalhe neste repositório.
Valem sobre preferências locais. Produto e arquitetura estão em
[`docs/analysis_artifacts/`](docs/analysis_artifacts/). Regras comuns ao perfil
estão cobertas pelos skills em `skills/` (incluindo `ordens-de-servico` e
`seguranca`); procedimentos operacionais estão em [`skills/`](skills/).

## Antes de qualquer ação

1. Li este arquivo por inteiro nesta sessão; se mudou, reli.
2. Sei qual issue/AC atendo e qual teste o prova.
3. Sei em qual branch e worktree estou; ambos derivam de `dev`.
4. Identidade local do worktree: o autor global do git (`git config --global
   user.name` / `user.email`), configurado localmente; agente como `Co-authored-by`.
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

- `Author:` o autor global do git (`git config --global user.name` /
  `git config --global user.email`), configurado localmente no worktree.
- `Co-authored-by: <nome do agente> <dev@incolume.com.br>` com o agente que
  executou.
- `Co-authored-by: OpenBot <335604065+openbotgit[bot]@users.noreply.github.com>`
  em todo commit de agente OpenBot, somente quando o OpenBot for identificado
  como executor. Detalhe:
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

## Release

Fluxo de fechamento de release (fim de escopo):

1. Criar a entrada em git tag `<release>` no formato Semantic Versioning, com
   etiqueta seguindo o padrão https://keepachangelog.com/ e resumo das issues
   de forma não técnica.
2. Utilizar o `gcl` para gerar o `CHANGELOG.md`.
3. Atualizar o `version.txt` e realizar o build em `dev`.
4. `git merge --no-ff tag/dev`.
5. Fixar a tag em `tags`.
6. `git merge --no-ff` com `main`.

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
- Cada tarefa concluída aplica versionamento (`uv version --bump alpha`), **depois** do merge em `dev`: ordem é merge → bump, um bump por merge. Nunca acumular merges sem bump.

## Skills

- Skills reutilizáveis estão em `skills/` (um diretório por skill, com `SKILL.md`).
- São descobertas e aplicadas automaticamente; não é necessário recriar o AGENTS.md
  ao adicionar ou atualizar skills. Consulte o skill aplicável antes de executar.

## Segurança

- Nenhum segredo no código, log ou commit.
