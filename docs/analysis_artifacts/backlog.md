# Backlog

Acompanhamento das demandas pendentes do projeto. A fonte de verdade é o
GitHub Issues; este arquivo resume o estado e aponta para as issues.

**Atualizado em:** 2026-12-04
**Base:** `dev` `2f04e2c` (`3.5.0.dev2`)
**Status:** ativo

## Em andamento

| Issue | Demanda | Estado | Próximo passo |
| --- | --- | --- | --- |
| [#59](https://github.com/development-incolume/incolume.py.utils/issues/59) | Corrigir anotações das tags `3.2.0` e `Unreleased` | Parcial | Publicar a correção da `3.2.0` e reapontar a `Unreleased` para o HEAD de `dev` |
| [#60](https://github.com/development-incolume/incolume.py.utils/issues/60) | Atualizar changelog | Implementado, issue aberta | Validar e encerrar a issue |

## Pendentes

| Issue | Demanda | Evidência |
| --- | --- | --- |
| [#19](https://github.com/development-incolume/incolume.py.utils/issues/19) | Implementar `slugify` | Sem ocorrências de `slugify` em `incolume/` ou `tests/` |
| [#35](https://github.com/development-incolume/incolume.py.utils/issues/35) | Descontinuar Poetry | `poetry-core` no build, `poetry.lock` e tasks com `poetry run` |
| [#36](https://github.com/development-incolume/incolume.py.utils/issues/36) | Marcar Poetry como obsoleto | Depreciação já registrada na `Unreleased`; validar e encerrar |
| [#61](https://github.com/development-incolume/incolume.py.utils/issues/61) | Configurar Trusted Publisher e validar attestations | `3.4.0` retorna `404` na Integrity API |
| [#62](https://github.com/development-incolume/incolume.py.utils/issues/62) | Remover suporte a Python 3.11 | `requires-python = ">=3.11,<4"` e classifier 3.11 presentes |
| [#64](https://github.com/development-incolume/incolume.py.utils/issues/64) | Corrigir hook `clean-commit-msg` | Hook inexistente bloqueia commit/push |
| [#65](https://github.com/development-incolume/incolume.py.utils/issues/65) | Remover secret `PYPI_API_TOKEN` | Secret ainda existe; workflow já usa OIDC |
| [#66](https://github.com/development-incolume/incolume.py.utils/issues/66) | Limpar worktrees e branches mergeadas | Worktrees `22`, `34` e `54` mergeados; `20` sem merge |
| [#67](https://github.com/development-incolume/incolume.py.utils/issues/67) | Corrigir teste semver e versão de desenvolvimento | Suíte vermelha: 20 falhas em `test_semver.py` com a versão `3.5.0.dev2` |

## Concluído

- **README impecável** — concluído pela issue
  [#37](https://github.com/development-incolume/incolume.py.utils/issues/37);
  o README atual já cobre descrição, instalação, uso, exemplos e desenvolvimento.
  Item removido deste backlog.
- **Compatibilidade Python 3.12–3.15** registrada na `Unreleased` pela issue
  [#50](https://github.com/development-incolume/incolume.py.utils/issues/50).
- **Depreciação do Poetry** registrada na `Unreleased` pela issue
  [#48](https://github.com/development-incolume/incolume.py.utils/issues/48).
- **Python 3.11 marcado como obsoleto** pela issue
  [#53](https://github.com/development-incolume/incolume.py.utils/issues/53).

## Observações

- A tag `Unreleased` remota aponta para `247b7b5` (02/12), atrás do HEAD de
  `dev` (`2f04e2c`).
- Os arquivos de `3.4.0` não têm attestation; a validação fica na issue #61.
- O secret `PYPI_API_TOKEN` só deve ser removido depois da validação OIDC
  (#65).
- Worktrees e branches antigos não bloqueiam o desenvolvimento, mas acumulam
  lixo operacional (#66).
