# CONFIG_MAP — Mapa de Itens de Configuração

Projeto: **To-Do List GCS**
Baseline: **v1.0.0**
Data: 2026-05-07

---

## 1. Política de Versionamento

Este projeto adota o **Versionamento Semântico (SemVer 2.0.0)** conforme especificado em [semver.org](https://semver.org/lang/pt-BR/).

O formato de versão segue o padrão: **MAJOR.MINOR.PATCH**

| Componente | Quando incrementar | Exemplo |
|---|---|---|
| **MAJOR** | Mudanças incompatíveis na API ou na estrutura do projeto | v1.0.0 → v2.0.0 |
| **MINOR** | Adição de funcionalidades mantendo compatibilidade | v1.0.0 → v1.1.0 |
| **PATCH** | Correções de bugs e ajustes menores | v1.0.0 → v1.0.1 |

**Regras adicionais:**
- Versões pré-release podem usar sufixos: `v1.1.0-beta.1`, `v1.1.0-rc.1`
- Tags Git devem seguir o formato `vMAJOR.MINOR.PATCH` (ex.: `v1.0.0`)
- Toda baseline corresponde a uma tag no repositório

---

## 2. Itens de Configuração (ICs)

### 2.1 Código-Fonte

| IC | Arquivo | Tipo | Descrição |
|---|---|---|---|
| IC-SRC-001 | `src/app.py` | Código Python | Módulo principal — CRUD de tarefas (adicionar, listar, concluir, remover) |

### 2.2 Testes

| IC | Arquivo | Tipo | Descrição |
|---|---|---|---|
| IC-TST-001 | `tests/test_app.py` | Código Python | Testes unitários com `unittest` para todas as funções do módulo principal |

### 2.3 Documentação

| IC | Arquivo | Tipo | Descrição |
|---|---|---|---|
| IC-DOC-001 | `README.md` | Markdown | Documentação geral do projeto (descrição, estrutura, execução) |
| IC-DOC-002 | `CONFIG_MAP.md` | Markdown | Este arquivo — mapa de ICs e política de versionamento |

### 2.4 Configuração

| IC | Arquivo | Tipo | Descrição |
|---|---|---|---|
| IC-CFG-001 | `config.env` | Variáveis de ambiente | Parâmetros de configuração da aplicação (ambiente, caminhos, log) |
| IC-CFG-002 | `config/tasks.json` | JSON | Arquivo de dados — armazenamento persistente das tarefas |
| IC-CFG-003 | `.gitignore` | Configuração Git | Regras de exclusão de arquivos do controle de versão |

### 2.5 Ferramentas e Dependências

| IC | Componente | Versão | Tipo | Descrição |
|---|---|---|---|---|
| IC-DEP-001 | Python | >= 3.10 | Runtime | Interpretador da linguagem |
| IC-DEP-002 | json (stdlib) | — | Biblioteca padrão | Serialização/deserialização de dados |
| IC-DEP-003 | os (stdlib) | — | Biblioteca padrão | Operações de sistema de arquivos |
| IC-DEP-004 | unittest (stdlib) | — | Biblioteca padrão | Framework de testes unitários |
| IC-DEP-005 | Git | >= 2.30 | Ferramenta SCM | Sistema de controle de versão |

---

## 3. Histórico de Baselines

| Tag | Data | Descrição |
|---|---|---|
| `v1.0.0` | 2026-05-07 | Baseline inicial — estrutura do projeto, CRUD de tarefas, testes e documentação |

---

## 4. Responsáveis

| Papel | Nome |
|---|---|
| Autor | José Felipe |
| Disciplina | Gerência de Configuração de Software — 2026/1 |
| Instituição | UFG — Instituto de Informática |
