# incolume.py.utils

[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Pacote de utilidades Python reutilizáveis do namespace `incolume.py.utils`. Fornece
ferramentas para manipulação de CPF, URLs, arquivos, números, decoradores e CLI.

## Instalação

```bash
uv add incolume.py.utils
# ou
pip install incolume.py.utils
```

Requer Python >= 3.11.

## Uso rápido

```python
from incolume.py.utils.cpf import validate_cpf
from incolume.py.utils.url import identify_dom_url_verbose

validate_cpf("123.456.789-09")
identify_dom_url_verbose("https://example.com/path")
```

## Módulos

| Módulo | Descrição |
|---|---|
| `cli` | Interface de linha de comando |
| `cpf` | Validação e geração de CPF |
| `decorators` | Decoradores reutilizáveis |
| `files` | Manipulação de arquivos (real filename, etc.) |
| `numerical` | Utilitários numéricos |
| `tools` | Ferramentas gerais |
| `url` | Manipulação e identificação de URLs |

## Exemplos

### CPF

```python
from incolume.py.utils.cpf import validate_cpf, generate_cpf

cpf = generate_cpf()
print(validate_cpf(cpf))  # True
```

### URL

```python
from incolume.py.utils.url import identify_dom_url_verbose

print(identify_dom_url_verbose("https://github.com/org/repo"))
```

## Desenvolvimento

```bash
uv sync
uv run pytest tests/
uv run ruff check incolume tests
uv run mypy incolume tests
uv run ty check incolume tests
```

## Contribuição

1. Abra uma issue antes de iniciar o trabalho.
2. Crie branch a partir de `dev` com worktree (`wt/<#issue>-<slug>`).
3. Siga Conventional Commits (um critério de aceite por commit).
4. Rode a QA canônica antes de commitar.
5. Abra PR apenas para `main`.

## Licença

MIT. Veja [LICENSE](LICENSE).

## Changelog

Veja [docs/about/CHANGELOG.md](docs/about/CHANGELOG.md).