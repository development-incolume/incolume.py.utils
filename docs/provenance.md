# Proveniência (provenance)

**Proveniência** descreve de onde um arquivo de release veio. No PyPI ela é
publicada como **attestations**: registros assinados e verificáveis sobre como,
quando e onde o pacote foi construído ou publicado. Cada attestation também é
registrada em um log de transparência público e imutável.

Este projeto publica com **Trusted Publishing** (OIDC do GitHub Actions) e gera
a **publish attestation** automaticamente no upload.

## O que a attestation garante

- Qual repositório e commit de origem foram usados.
- Qual plataforma (GitHub Actions) e qual workflow publicaram.
- Que a identidade usada no upload corresponde ao Trusted Publisher configurado
  no PyPI.

Ela **não** garante que o código é seguro nem que o ambiente de build é
confiável; prova apenas a origem do arquivo.

## Trusted Publisher

Configuração feita uma vez em **PyPI → projeto → Publishing → Add a new
publisher → GitHub**:

| Campo | Valor |
| --- | --- |
| Owner | `development-incolume` |
| Repository | `incolume.py.utils` |
| Workflow | `release.yml` |
| Environment | `pypi` |

O workflow precisa solicitar OIDC com `permissions.id-token: write`. O upload
não usa usuário, senha nem `PYPI_API_TOKEN`.

> Trusted Publishing **não funciona dentro de reusable workflow**
> (`workflow_call`): o publisher é identificado pelo arquivo que pede o OIDC.
> Por isso a publicação fica em um único workflow não reutilizável,
> `.github/workflows/release.yml`.

## Como o release publica

`.github/workflows/release.yml` roda em dois casos:

- **Tag** no formato `[0-9]*` (ex.: `3.4.1`).
- **Manual** (`workflow_dispatch`), exigindo o input `tag`.

O job usa o environment `pypi`, faz checkout da tag, constrói sdist e wheel,
publica o GitHub Release e envia os arquivos ao PyPI com
`pypa/gh-action-pypi-publish`. A publish attestation é gerada por padrão.

Após a primeira publicação via OIDC, o secret `PYPI_API_TOKEN` pode ser
removido do repositório.

## Verificar uma attestation

### Integrity API

A [Integrity API](https://docs.pypi.org/api/integrity/) expõe o objeto de
provenance de cada arquivo:

```bash
PROJECT=incolumepy.utils
VERSION=<versao>
FILE=incolumepy_utils-${VERSION}.tar.gz   # ajuste conforme o arquivo no PyPI

curl -s -H "Accept: application/vnd.pypi.integrity.v1+json" \
  "https://pypi.org/integrity/${PROJECT}/${VERSION}/${FILE}/provenance" | jq .
```

- `200`: provenance disponível.
- `404`: o arquivo não tem attestation.
- `403` / `406`: acesso temporariamente desabilitado ou `Accept` inválido.

O JSON traz `attestation_bundles` com as attestations e o `publisher`
(owner, repositório, workflow e environment).

### Verificação criptográfica

A CLI [`pypi-attestations`](https://pypi.org/project/pypi-attestations/) baixa o
arquivo e o provenance, confere o publisher esperado e valida a assinatura:

```bash
pypi-attestations verify pypi \
  --repository https://github.com/development-incolume/incolume.py.utils \
  <url-do-arquivo-no-pypi>
```

A URL direta do arquivo aparece na página do release em **Download files**.

## Avisos do PyPI

| Aviso | Significado | O que fazer |
| --- | --- | --- |
| Incomplete provenance | Parte dos arquivos do release sem attestation | Conferir se todos passaram pelo workflow |
| Inconsistent provenance | Arquivos do mesmo release com origens diferentes | Confirmar que todas as origens são controladas pelo projeto |
| Change of provenance | Origem/pipeline diferente do release anterior (janela de 14 dias) | Confirmar migração intencional |
| Loss of provenance | O projeto deixou de gerar attestation | Revisar configuração do publisher |

## Limitações

- Attestation prova origem, não segurança do código.
- Confiar na attestation implica confiar na organização que a emitiu.
- Este projeto usa apenas **publish attestation**; **SLSA build provenance**
  não está configurada.
- A verificação ainda não é nativa em `pip`/`uv`; use a Integrity API ou
  `pypi-attestations`.

## Referências

- [Checking Provenance — PyPI](https://docs.pypi.org/using-pypi/package-security/provenance/)
- [Publishing with a Trusted Publisher](https://docs.pypi.org/trusted-publishers/using-a-publisher/)
- [Producing attestations](https://docs.pypi.org/attestations/producing-attestations/)
- [Consuming attestations](https://docs.pypi.org/attestations/consuming-attestations/)
- [Integrity API](https://docs.pypi.org/api/integrity/)
