# To-Do List - Gerência de Configuração de Software

Projeto acadêmico desenvolvido para a disciplina **Gerência de Configuração de Software (GCS) 2026/1** do curso de Engenharia de Software da Universidade Federal de Goiás (UFG) — Instituto de Informática (INF).

**Professora:** Sofia Costa Paiva

## Descrição

Aplicação simples de gerenciamento de tarefas (To-Do List) em Python, utilizada como base para exercícios de controle de versão, baselines e gerência de configuração.

## Estrutura do Projeto

```
desafio-baseline/
├── src/                  # Código-fonte da aplicação
│   └── app.py            # Módulo principal (CRUD de tarefas)
├── tests/                # Testes automatizados
│   └── test_app.py       # Testes unitários (unittest)
├── docs/                 # Documentação complementar
├── config/               # Arquivos de dados/configuração
│   └── tasks.json        # Armazenamento das tarefas
├── config.env            # Variáveis de ambiente
├── CONFIG_MAP.md         # Mapa de Itens de Configuração
├── .gitignore            # Regras de exclusão do Git
└── README.md             # Este arquivo
```

## Pré-requisitos

- Python 3.10 ou superior

## Como Executar

```bash
cd src
python app.py
```

## Como Rodar os Testes

```bash
python -m unittest tests/test_app.py
```

## Versionamento

Este projeto utiliza **Versionamento Semântico (SemVer)**. Consulte o arquivo `CONFIG_MAP.md` para detalhes sobre a política de versionamento e os Itens de Configuração.

## Licença

Projeto acadêmico — uso educacional.
