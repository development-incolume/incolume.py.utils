# AGENTS.md — regras do projeto

Regras para qualquer agente, pessoa ou IDE que trabalhe neste repositório.
Valem sobre preferências locais. Produto e arquitetura estão em
[`docs/analysis_artifacts/`](docs/analysis_artifacts/). Regras comuns ao perfil
estão em `C:/Users/ricardobn/projetos/aia/AGENTS.md` e não são duplicadas aqui.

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
- Testes: `pytest`.
- Qualidade: `ruff check`, `ruff format`, `mypy`, `ty`.
- QA canônica: `ruff check --fix`, `ruff format`, `mypy`, `ty check`, `pytest`.

## Dependências

- Nenhuma biblioteca sem aprovação explícita do usuário.
- `uv add`/`pip install` só depois de "aprovado".

## Identidade e autoria

- `Author:` `Britodfbr <brito@incolume.com.br>`.
- `Co-authored-by: OpenBot <335604065+openbotgit[bot]@users.noreply.github.com>`
  em todo commit de agente OpenBot.

## Git e entrega

- Toda alteração tem issue aberta antes do trabalho; encerrada ao final.
- Branch derivado de `dev`, worktree, AC.
- `dev` é a branch de integração; `main` só recebe escopo fechado.
- Merge `--no-ff`, sempre com rebase em `dev` antes.
- PR apenas para `main`/`master`.
- Remover worktree após merge e `git worktree prune`.

## Versionamento

- Semver. Versão em `pyproject.toml`, só via `uv version`.
- Primeira tarefa do ciclo: `uv version --bump minor --bump alpha`.
- Tarefas seguintes: `uv version --bump alpha`.
- Commit de versão em `dev` após merge: `build: incolume-py-utils <versão>`.
- CHANGELOG gerado por `incolume.py.changelog`, nunca à mão.

## Commits

- Conventional Commits 1.0.0, um AC por commit atômico.
- `Closes #<id>` obrigatório no commit que conclui a issue.

## Skills

- Skills reutilizáveis estão em `skills/` (um diretório por skill, com `SKILL.md`).
- Consulte o skill aplicável antes de executar a tarefa correspondente.

## Subdemandas e versionamento

- Uma tarefa = uma issue. Subdemandas viram sub-issues, nunca se agrupam em uma
  issue só.
- Cada tarefa concluída aplica versionamento (`uv version --bump alpha`) e o
  commit de versão fica em `dev`.
