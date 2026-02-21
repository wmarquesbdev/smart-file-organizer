# Smart File Organizer

Organizador de arquivos em Python que classifica e move arquivos automaticamente. Ele não olha só a extensão — lê o nome do arquivo pra decidir a categoria certa.

Exemplo: `planilha_custos.pdf` vai pra `Planilhas/` e não pra `Documentos/`, porque detecta "planilha" no nome.

## Como funciona

Pra cada arquivo, o programa calcula uma pontuação por categoria:

- Extensão bate com a categoria = +3 pontos
- Palavra-chave no nome bate = +1 ponto
- Categoria com mais pontos ganha

Se nenhuma categoria pontuar, o arquivo vai pra `Outros/`.

## Como usar

Gerar arquivos de teste:
```bash
python criar_testes.py
```

Rodar em modo simulação (não move nada, só mostra):
```bash
python organizer.py test_files
```

Rodar de verdade:
```bash
python organizer.py test_files --executar
```

## Estrutura

```
smart-file-organizer/
├── organizer.py       - código principal
├── criar_testes.py    - gera arquivos pra testar
├── .gitignore
└── README.md
```

## Tecnologias

- Python 3
- Sem dependências externas