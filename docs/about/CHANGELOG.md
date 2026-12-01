# CHANGELOG


All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0), this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html) and [Conventional Commit](https://www.conventionalcommits.org/pt-br/v1.0.0).

This file was automatically generated for [incolume.py.changelog](https://github.com/development-incolume/incolume.py.changelog/tree/1.10.0)

---


## [WIP]	 &#8212; 	2023-09-12:
### Added
  - Para novos recursos.;
### Fixed
  - Para qualquer correção de bug.;
### Changed
  - Para alterações em recursos existentes.;
### Deprecated
  - Para recursos que serão removidos nas próximas versões.;
### Removed
  - Para recursos removidos nesta versão.;
### Security
  - Em caso de vulnerabilidades.;
  - Em caso de vulnerabilidades.;

## [Unreleased]	 &#8212; 	2025-09-06:
### Added
  - Compatibilidade com Python 3.12, 3.13, 3.14 e 3.15;
  - Recuperacao total do projeto arquivado incolumepy.utils;
  - Ferramentas de lint: pylint, ruff, blue, isort;
### Deprecated
  - Compatibilidade com Python 3.11 (sera removida na proxima stable).;
  - Compatibilidade com Python 3.8;
  - Changelog_header marcado como obsoleto;
  - Changelog_footer marcado como obsoleto;
  - Gerenciador poetry sera removido em versao futura;
  - Migre para uv;
  - Utils.changelog;
### Fixed
  - Correcao na automacao make clean;
  - Correcao na captura de data do git commit;
  - Correcao na captura de git log sem mensagem;
### Removed
  - Desativado compatibilidade com python 3.7;
  - Desativado ambiente tox para Python 3.7;
### Security
  - Estudo de compatibilidade com Python 3.12;
### Changed
  - Migrado projeto gitlab para github atualizacao do namespace de incolumepy.utils para incolume.py.utils;
  - Suite de documentacao sphinx substituida para MKDocs;
  - Recuperacao do projeto incolumepy.utils como incolume.py.utils;
  - Obsoleted: Python 3.8 descontinuado;
  - Python 3.9 descontinuado;

## [3.3.1]	 &#8212; 	2026-11-30:
### Changed
  - Documentar fluxo de release no AGENTS.md;
  - Refazer entrada do changelog 3.3.0 conforme keepachangelog;
  - Renomear tag v3.3.0 para 3.3.0;
  - Registrar ordem merge->bump e rodape dos trailers em AGENTS e skill montar-commit.;

## [3.3.0]	 &#8212; 	2026-11-30:
### Added
  - Skills incolume adicionadas ao projeto (ordens de serviço e segurança);
  - AGENTS.md adicionado ao repositório;
### Changed
  - Identidade local do worktree tornada genérica (autor global do git);
  - Descoberta de skills tornada automática;
  - Regras do AGENTS mapeadas para skills;
  - Co-autor OpenBot condicionado à identificação do agente executor;

## [3.2.2]	 &#8212; 	2026-11-28:
### Changed
  - Atualizado url do projeto para execução CI/CD;

## [3.2.1]	 &#8212; 	2026-11-28:
### Changed
  - Workflow dispatch configurado para CI/CD;

## [3.2.0]	 &#8212; 	2026-11-28:
### Added
  - Verificação de tipos com ty;
  - Hooks Git via pre-commit com plugin incolume.py.githooks;
  - Estrutura de worktrees para desenvolvimento;
  - Atualização automática do changelog com incolume.py.changelog;
### Changed
  - Configurações do projeto centralizadas e refinadas;
  - Módulos reestruturados e nomenclatura padronizada;
  - Suporte a versões antigas do Python descontinuado (3.7, 3.8, 3.9 e 3.10);
  - Quality assurance com lint, tipagem e testes automatizados;
### Fixed
  - Divulgação de métodos públicos;
  - Lint e formatação de código;
### Removed
  - Compatibilidade com versões obsoletas do Python (3.7, 3.8, 3.9 e 3.10);
  - Ferramentas substituídas (blue, black e pylint);

## [3.1.0]	 &#8212; 	2026-03-16:
### Deprecated
  - Compatibilidade com Python 3.8;
  - `changelog_header` marcado como obsoleto;
  - `changelog_footer` marcado como obsoleto;
### Removed
  - Desativado compatibilidade com python 3.7;
  - Desativado ambiente tox;
### Added
  - Ferramentas de lint: pylint, ruff, blue, isort;
### Changed
  - Migrado projeto `gitlab` para `github` atualização do namespace de `incolumepy.utils` para `incolume.py.utils`;
  - Suite de documentação `sphinx` substituída para `MKDocs`;

## [3.0.0]	 &#8212; 	2025-09-07:
### Deprecated
  - Compatibilidade com Python 3.8;
  - `changelog_header` marcado como obsoleto;
  - `changelog_footer` marcado como     obsoleto;
  - Utils.changelog;
### Fixed
  - Correção     na automação `make clean`;
  - Correção na captura de data do `git commit`;
  - Correção na captura de `git log` sem mensagem;
### Removed
  - Desativado compatibilidade com python 3.7;
  - Desativado ambiente tox para Python 3.7;
### Security
  - Estudo de compatibilidade com Python 3.12;
### Added
  - Ferramentas de lint: pylint, ruff, blue, isort;
  - Recuperação total do projeto arquivado`incolumepy.utils`;
### Changed
  - Migrado projeto `gitlab` para `github` atualização do namespace de `incolumepy.utils` para `incolume.py.utils`;
  - Suite de documentação `sphinx` substituída para `MKDocs`;
  - Recuperação do projeto `incolumepy.utils` como `incolume.py.utils`;
  - Obsoleted: Python 3.8 descontinuado;
  - Python 3.9 descontinuado;

## [3.0.0rc1]	 &#8212; 	2023-10-13:
### Added
  - Ferramentas de lint: pylint, ruff, blue, isort;
### Changed
  - Atualização do namespace para incolume.py.utils;
  - Suite de documentação atualizada para MKDocs;

## [3.0.0rc0]	 &#8212; 	2023-10-13:
### Changed
  - Atualização do namespace para incolume.py.utils;

## [2.11.0]	 &#8212; 	2023-10-13:
### Deprecated
  - Compatibilidade com Python 3.8;
  - `changelog_header` marcado como obsoleto;
  - `changelog_footer` marcado como obsoleto;
### Removed
  - Desativado compatibilidade com python 3.7;
  - Desativado ambiente tox para Python 3.7;
### Fixed
  - Correção na automação `make clean`;
  - Correção na captura de data do `git commit`;
  - Correção na captura de `git log` sem mensagem;
### Security
  - Estudo de compatibilidade com Python 3.12;

## [2.10.0]	 &#8212; 	2023-09-04:
### Added
  - Proteção contra quebra de execução para entradas do 'git tag' fora dos padrões: Versionamento Semântico, Keep a Changelog e Conventional Commit;
  - Acrescimo de parametro via script (-p, --with_prereleases) para controle de entradas de pré-lançamentos no CHANGELOG.md;
### Changed
  - 100% de cobertura atingido para testes nos códigos implementados;

## [2.9.0]	 &#8212; 	2023-09-02:
### Added
  - Acrescentado automação para preminor via makefile;
### Changed
  - Downgrade em definição de typehint, para funcionamento adequado em Python 3.7+;
  - Regex de validação implementado separadamente;
### Deprecated
  - Compatibilidade com Python 3.7;
### Fixed
  - Seleção automática dos idiomas para labels default "all";
### Removed
  - Desativado compatibilidade com python 3.6-;
  - Desativado ambiente tox para Python 3.6;
### Security
  - Vulnerabilidade encontrada, sem impacto direto na API, nos pacotes: tornado version 6.1, py version 1.11.0, notebook version 6.4.10, nbconvert version 6.0.7, jupyter-core version 4.9.2, ipywidgets version 7.7.2, ipython version 7.16.3;

## [2.8.0]	 &#8212; 	2023-07-22:
### Added
  - Adicionado Unreleased/Não publicado para o número de versão conforme indicado por https://keepachangelog.com/en/1.1.0/;
  - Adicionado uma nova seção Unreleased/Não publicado no topo baseado nas tags registradas no git;
  - Implementado a tradução para labels de mudanças ptBR -> enUS;
  - Implementado tradução automática em labels de mudança pt-BR -> en-US;
  - Implementado nova função iter_logs();
### Changed
  - Permitido o uso de labels (Added|Changed|Deprecated|Removed|Fixed|Security) em pt-BR;
  - Fatorado código para changelog_body();
### Fixed
  - Formatação visual para CHANGELOG.md retirado link quebrado para 1ª release;

## [2.7.1]	 &#8212; 	2023-07-18:
### Fixed
  - Acrescentados parametros ausentes para os comandos (gcl, gchangelog, gencl, changelog);

## [2.7.0]	 &#8212; 	2023-07-18:
### Added
  - Acrescentado CLI - Command Line Interface, para o módulo incolumepy.utils.changelog (gcl, gchangelog, gencl, changelog);
### Changed
  - Adequação da formatação visual do arquivo CHANGELOG.md com https://keepachangelog.com/pt-BR/1.0.0/;
  - Atualização da documetação inicial via README;

## [2.7.0-rc.1]	 &#8212; 	2023-07-17:
### Changed
  - Atualização da documetação inicial via README;

## [2.7.0-rc.0]	 &#8212; 	2023-07-17:
### Changed
  - Adequação da formatação visual do arquivo CHANGELOG.md com https://keepachangelog.com/pt-BR/1.0.0/;

## [2.6.0]	 &#8212; 	2023-07-11:
### Added
  - Ampliado abrangência para Python3.11;
  - Documentação compilada acrescentada ao versionamento;
  - Lint pylama;
  - Compatibilidade com Python 3.11;
  - Documentação no formato HTML;
  - Ordenação de etiquetas no CHANGELOG.md;
  - Encapsulamento Mock em testes de acesso a arquivos;
  - Módulo incolumepy.utils.changelog para tratar de recuros do changelog;
  - Aderência a convensão de commit disponível em https://www.conventionalcommits.org/pt-br/v1.0.0/;
  - Aderência a Keep a Changelog disponível em https://keepachangelog.com/pt-BR/1.0.0/;
### Changed
  - 'make setup' aperfeisoado para configuração do ambiente em apenas um comando;
  - Aplicado ISO8601 para data em registros automatizados via comando make;
  - Automação de script para gerar release e patch via comando make;
  - Estilização do CHANGELOG.md;
  - Cobertura de 100% em incolumepy.utils.__init__.py;
  - Alteração nas regras githooks para melhoria de gerenciamento do projeto e garantir o versionamento semântico disponível em https://semver.org/lang/pt-BR/;
  - Estilo visual atualizado;
  - Estilização em cores para resposta de commits;
  - Branches main/master protegido contra alterações indevidas;
  - Politica de validação com Black e isort diretamente via git hooks;
  - Mensagens geradas pela ferramenta poetry autenticadas na execução;
  - 100% de cobertura atingido;
  - Complexidade ciclomática limitada (5);
  - Aualizado pacotes de dependências do projeto;
  - Melhoria nos processos automatizados;
  - Refinamento na configuração do pylint;
  - Refinamento na configuração do pylama;
### Deprecated
  - Função "incolumepy.utils.update_changelog" tornada obsoleta em favor "incolumepy.utils.changelog.update_changelog";
### Removed
  - Lint flake8 substituído por lint pylama;
  - Compatibilidade com Python 3.6;
  - Pacote coverage;
  - Pacote jupyter;
  - Refinamento da configuração com as novas funcionalidades.;
  - Suite de testes nose desativada permanentemente;

## [2.6.0rc5]	 &#8212; 	2022-12-12:
### Changed
  - Estilização em cores para resposta de commits;
  - Branches main/master protegido contra alterações indevidas;
  - Politica de validação com Black e isort diretamente via git hooks;
  - Mensagens geradas pela ferramenta poetry autenticadas na execução;

## [2.6.0rc4]	 &#8212; 	2022-12-08:
### Changed
  - 100% de cobertura atingido;
  - Complexidade ciclomática limitada (5);
  - Aualizado pacotes de dependências do projeto;
  - Melhoria nos processos automatizados;
  - Refinamento na configuração do pylint;
  - Refinamento na configuração do pylama;
### Removed
  - Pacote coverage;
  - Pacote jupyter;

## [2.6.0rc3]	 &#8212; 	2022-12-06:
### Changed
  - Refinamento da configuração com as novas funcionalidades.;

## [2.6.0rc2]	 &#8212; 	2022-12-06:
### Added
  - Lint pylama;
  - Compatibilidade com Python 3.11;
  - Documentação no formato HTML;
### Removed
  - Lint flake8 substituído por lint pylama;
  - Compatibilidade com Python 3.6;

## [2.6.0rc1]	 &#8212; 	2022-12-05:
### Added
  - Ampliado abrangência para Python3.11;
  - Documentação compilada acrescentada ao versionamento;
  - Ordenação de etiquetas no CHANGELOG.md;
  - Encapsulamento Mock em testes de acesso a arquivos;
### Changed
  - Aperfeiçoado o camando 'make setup' para configuração do ambiente em apenas uma execução;
  - Aplicado ISO8601 para data em registros automatizados via comando make;
  - Automação de script para gerar release e patch via comando make;
### Removed
  - Suite de testes nose desativada permanentemente;

## [2.6.0-rc.0]	 &#8212; 	2022-12-03:
### Added
  - Módulo incolumepy.utils.changelog para tratar de recuros do changelog;
  - Aderência a convensão de commit disponível em https://www.conventionalcommits.org/pt-br/v1.0.0/;
  - Aderência a Keep a Changelog disponível em https://keepachangelog.com/pt-BR/1.0.0/;
### Changed
  - Estilização do CHANGELOG.md;
  - Cobertura de 100% em incolumepy.utils.__init__.py;
  - Alteração nas regras githooks para melhoria de gerenciamento do projeto e garantir o versionamento semântico disponível em https://semver.org/lang/pt-BR/;
### Deprecated
  - Função "incolumepy.utils.update_changelog" tornada obsoleta em favor "incolumepy.utils.changelog.update_changelog";

## [2.5.4]	 &#8212; 	2022-03-13:
### Added
  - Documentação automatizada com sphinx;

## [2.5.3]	 &#8212; 	2022-03-13:
### Changed
  - Utils.files.realfilename Fatorado para sanar complexidade ciclomática.;

## [2.5.2]	 &#8212; 	2022-03-13:
### Changed
  - Correções lint style;
  - Visual CHANGELOG;

## [2.5.1]	 &#8212; 	2022-03-12:
### Removed
  - Pacotes obsoletos removidos.;

## [2.5.0]	 &#8212; 	2022-03-12:
### Added
  - Geração do CHANGELOG, padronizado de acordo com 'keep a changelog';
  - E geração automática com entradas extraídas de git/tags.;

## [2.4.1]	 &#8212; 	2022-03-08:
### Fixed
  - Correções em update_changelog;

## [2.4.0]	 &#8212; 	2022-03-07:
### Added
  - Método update_changelog acrescentado;

## [2.3.0]	 &#8212; 	2022-02-16:
### Added
  - Acrescentado Método identify_dom_url_verbose;

## [2.2.0]	 &#8212; 	2022-02-16:
### Added
  - Retrocompatibilidade Python3.6+ garantida.;

## [2.1.0]	 &#8212; 	2022-02-16:
### Added
  - Módulo 'incolumepy.utils.url' acrescentado;

## [2.0.0]	 &#8212; 	2022-02-16:
### Changed
  - Atualização de teste para key_sort_2_versions;
  - Gerenciador de pacotes alterado para poetry;
  - Redefinição de estrutura;
  - Switch de testes alterado para pytest;
### Deprecated
  - Funcionalidades obsoletas sinalizadas como deprecated.;
### Removed
  - Módulo incolumepy.utils.sequences deixou de existir;

## [2.0.0-rc.2]	 &#8212; 	2022-02-15:
### Changed
  - Atualização de teste para key_sort_2_versions;

## [2.0.0-rc.1]	 &#8212; 	2022-02-15:
### Deprecated
  - Funcionalidades obsoletas sinalizadas como deprecated.;

## [2.0.0-rc.0]	 &#8212; 	2022-02-15:
### Changed
  - Redefinição de estrutura;

## [1.7.0]	 &#8212; 	2022-02-15:
### Added
  - Acrescentado milhar e key_sort_2_versions;

## [1.6.3]	 &#8212; 	2022-02-01:
### Fixed
  - Correção de pane FileNotFoundError;

## [1.6.2]	 &#8212; 	2022-01-30:
### Changed
  - Refactor espectro de busca para namespace;

## [1.6.1]	 &#8212; 	2022-01-24:
### Fixed
  - Diversas pequenas Correções;

## [1.6.0]	 &#8212; 	2022-01-23:
### Removed
  - Metodos obsoletos desativados;

## [1.5.0]	 &#8212; 	2022-01-22:
### Added
  - Aplicado utilização de linters, e integrado ao tox e Makefile;

## [1.4.0]	 &#8212; 	2022-01-21:
### Added
  - Makefile adicionado com funções básicas;

## [1.3.2]	 &#8212; 	2022-01-21:
### Changed
  - Atualização do README;

## [1.3.1]	 &#8212; 	2022-01-21:
### Fixed
  - Filemode para githooks corrigidos;

## [1.3.0]	 &#8212; 	2022-01-21:
### Added
  - Githooks acrescentados;

## [1.2.0]	 &#8212; 	2022-01-21:
### Changed
  - Unificado versionamento com pyproject.toml;

## [1.1.1]	 &#8212; 	2020-12-03:
### Changed
  - Atualização de configurações;

## [1.1.0]	 &#8212; 	2018-11-22:
### Added
  - Novas funcionalidades acrescentadas;

## [1.0.1]	 &#8212; 	2018-10-19:
### Added
  - Acrescentado o logging para realfilename;

## [1.0.0]	 &#8212; 	2018-10-19:
### Added
  - Acrescentado o modulo decorator;

## [0.9.4]	 &#8212; 	2018-06-09:
### Fixed
  - Chamada do pacote utils através do Namespace;

## [0.9.3]	 &#8212; 	2018-06-08:
### Fixed
  - Nova implementação para incolumepy.utils.utils.namespace;

## [0.9.2]	 &#8212; 	2018-06-08:
### Fixed
  - Package incolumepy.utils.sequencias remaked into incolumepy.sequencias;

## [0.9.1]	 &#8212; 	2018-06-01:
### Fixed
  - Corrigido namespace;

## [0.9.0]	 &#8212; 	2018-05-31:
### Added
  - Nonexequi para restrição de execução em serie;

## [0.8.0]	 &#8212; 	2018-05-22:
### Added
  - Adicionado a função ll();

## [0.7.2]	 &#8212; 	2018-05-12:
### Changed
  - Atualização EXAMPLE.rst;

## [0.7.1]	 &#8212; 	2018-05-12:
### Fixed
  - Atualizações no setup;
  - Evolução na apresentação da documentação;

## [0.7.0]	 &#8212; 	2018-05-12:
### Added
  - Added incolumepy.utils.files.ll;

## [0.6.0]	 &#8212; 	2018-05-05:
### Added
  - Automatic tests adding;

## [0.5.0]	 &#8212; 	2018-05-04:
### Added
  - Incolumepy.utils.files adding;

## [0.4.0]	 &#8212; 	2018-05-04:
### Added
  - Incolumepy.utils.fake_cpf adding;

## [0.3.0]	 &#8212; 	2018-05-04:
### Added
  - Incolumepy.utils.sequencia;

## [0.2.0]	 &#8212; 	2018-05-04:
### Added
  - Implementação para def namespace;

## 0.1.0	 &#8212; 	2018-05-04:
### Added
  - Initial Commit;

---

[0.2.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.1.0...0.2.0
[0.3.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.2.0...0.3.0
[0.4.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.3.0...0.4.0
[0.5.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.4.0...0.5.0
[0.6.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.5.0...0.6.0
[0.7.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.6.0...0.7.0
[0.7.1]: https://github.com/development-incolume/incolume.py.utils/compare/0.7.0...0.7.1
[0.7.2]: https://github.com/development-incolume/incolume.py.utils/compare/0.7.1...0.7.2
[0.8.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.7.2...0.8.0
[0.9.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.8.0...0.9.0
[0.9.1]: https://github.com/development-incolume/incolume.py.utils/compare/0.9.0...0.9.1
[0.9.2]: https://github.com/development-incolume/incolume.py.utils/compare/0.9.1...0.9.2
[0.9.3]: https://github.com/development-incolume/incolume.py.utils/compare/0.9.2...0.9.3
[0.9.4]: https://github.com/development-incolume/incolume.py.utils/compare/0.9.3...0.9.4
[1.0.0]: https://github.com/development-incolume/incolume.py.utils/compare/0.9.4...1.0.0
[1.0.1]: https://github.com/development-incolume/incolume.py.utils/compare/1.0.0...1.0.1
[1.1.0]: https://github.com/development-incolume/incolume.py.utils/compare/1.0.1...1.1.0
[1.1.1]: https://github.com/development-incolume/incolume.py.utils/compare/1.1.0...1.1.1
[1.2.0]: https://github.com/development-incolume/incolume.py.utils/compare/1.1.1...1.2.0
[1.3.0]: https://github.com/development-incolume/incolume.py.utils/compare/1.2.0...1.3.0
[1.3.1]: https://github.com/development-incolume/incolume.py.utils/compare/1.3.0...1.3.1
[1.3.2]: https://github.com/development-incolume/incolume.py.utils/compare/1.3.1...1.3.2
[1.4.0]: https://github.com/development-incolume/incolume.py.utils/compare/1.3.2...1.4.0
[1.5.0]: https://github.com/development-incolume/incolume.py.utils/compare/1.4.0...1.5.0
[1.6.0]: https://github.com/development-incolume/incolume.py.utils/compare/1.5.0...1.6.0
[1.6.1]: https://github.com/development-incolume/incolume.py.utils/compare/1.6.0...1.6.1
[1.6.2]: https://github.com/development-incolume/incolume.py.utils/compare/1.6.1...1.6.2
[1.6.3]: https://github.com/development-incolume/incolume.py.utils/compare/1.6.2...1.6.3
[1.7.0]: https://github.com/development-incolume/incolume.py.utils/compare/1.6.3...1.7.0
[2.0.0-rc.0]: https://github.com/development-incolume/incolume.py.utils/compare/1.7.0...2.0.0-rc.0
[2.0.0-rc.1]: https://github.com/development-incolume/incolume.py.utils/compare/2.0.0-rc.0...2.0.0-rc.1
[2.0.0-rc.2]: https://github.com/development-incolume/incolume.py.utils/compare/2.0.0-rc.1...2.0.0-rc.2
[2.0.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.0.0-rc.2...2.0.0
[2.1.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.0.0...2.1.0
[2.2.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.1.0...2.2.0
[2.3.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.2.0...2.3.0
[2.4.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.3.0...2.4.0
[2.4.1]: https://github.com/development-incolume/incolume.py.utils/compare/2.4.0...2.4.1
[2.5.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.4.1...2.5.0
[2.5.1]: https://github.com/development-incolume/incolume.py.utils/compare/2.5.0...2.5.1
[2.5.2]: https://github.com/development-incolume/incolume.py.utils/compare/2.5.1...2.5.2
[2.5.3]: https://github.com/development-incolume/incolume.py.utils/compare/2.5.2...2.5.3
[2.5.4]: https://github.com/development-incolume/incolume.py.utils/compare/2.5.3...2.5.4
[2.6.0-rc.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.5.4...2.6.0-rc.0
[2.6.0rc1]: https://github.com/development-incolume/incolume.py.utils/compare/2.6.0-rc.0...2.6.0rc1
[2.6.0rc2]: https://github.com/development-incolume/incolume.py.utils/compare/2.6.0rc1...2.6.0rc2
[2.6.0rc3]: https://github.com/development-incolume/incolume.py.utils/compare/2.6.0rc2...2.6.0rc3
[2.6.0rc4]: https://github.com/development-incolume/incolume.py.utils/compare/2.6.0rc3...2.6.0rc4
[2.6.0rc5]: https://github.com/development-incolume/incolume.py.utils/compare/2.6.0rc4...2.6.0rc5
[2.6.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.6.0rc5...2.6.0
[2.7.0-rc.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.6.0...2.7.0-rc.0
[2.7.0-rc.1]: https://github.com/development-incolume/incolume.py.utils/compare/2.7.0-rc.0...2.7.0-rc.1
[2.7.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.7.0-rc.1...2.7.0
[2.7.1]: https://github.com/development-incolume/incolume.py.utils/compare/2.7.0...2.7.1
[2.8.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.7.1...2.8.0
[2.9.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.8.0...2.9.0
[2.10.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.9.0...2.10.0
[2.11.0]: https://github.com/development-incolume/incolume.py.utils/compare/2.10.0...2.11.0
[3.0.0rc0]: https://github.com/development-incolume/incolume.py.utils/compare/2.11.0...3.0.0rc0
[3.0.0rc1]: https://github.com/development-incolume/incolume.py.utils/compare/3.0.0rc0...3.0.0rc1
[3.0.0]: https://github.com/development-incolume/incolume.py.utils/compare/3.0.0rc1...3.0.0
[3.1.0]: https://github.com/development-incolume/incolume.py.utils/compare/3.0.0...3.1.0
[3.2.0]: https://github.com/development-incolume/incolume.py.utils/compare/3.1.0...3.2.0
[3.2.1]: https://github.com/development-incolume/incolume.py.utils/compare/3.2.0...3.2.1
[3.2.2]: https://github.com/development-incolume/incolume.py.utils/compare/3.2.1...3.2.2
[3.3.0]: https://github.com/development-incolume/incolume.py.utils/compare/3.2.2...3.3.0
[3.3.1]: https://github.com/development-incolume/incolume.py.utils/compare/3.3.0...3.3.1
[Unreleased]: https://github.com/development-incolume/incolume.py.utils/compare/3.3.1...Unreleased
[WIP]: https://github.com/development-incolume/incolume.py.utils/compare/Unreleased...WIP
