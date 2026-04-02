# Calculadora API

Projeto Avaliativo desenvolvido para a disciplina Programacao de Sistemas Distribuidos da Universidade dos Grandes Lagos - UNILAGO, sob supervisao do Professor [Gleydes Oliveira](https://github.com/gleydes).

## Descricao

Este projeto implementa uma calculadora web com:

- Backend em FastAPI
- Frontend em HTML, CSS e JavaScript
- Persistencia local com SQLite
- Historico das operacoes realizadas

A aplicacao permite executar operacoes matematicas basicas, consumir multiplos endpoints da API e visualizar o historico salvo localmente.

## Funcionalidades

- Soma
- Subtracao
- Multiplicacao
- Divisao com validacao para divisao por zero
- Consulta de historico
- Interface web servida pelo proprio backend

## Estrutura do Projeto

```text
calculadora_api/
|-- docs/
|   `-- artigo.tex
|-- front.html
|-- main.py
|-- requirements.txt
|-- test_client.py
|-- README.md
`-- .gitignore
```

## Tecnologias Utilizadas

- Python
- FastAPI
- Uvicorn
- Pydantic
- SQLite
- HTML
- CSS
- JavaScript

## Endpoints da API

### GET

- `/`: carrega a interface web
- `/api`: retorna uma mensagem simples da API
- `/health`: verifica se a API esta online
- `/historico`: lista o historico das operacoes salvas

### POST

- `/soma`
- `/subtracao`
- `/multiplicacao`
- `/divisao`

Exemplo de corpo JSON:

```json
{
  "a": 10,
  "b": 5
}
```

## Como Executar o Projeto

### 1. Criar um ambiente virtual

No PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

Se o comando `python` nao estiver disponivel no seu ambiente, voce pode usar o Python ja gerenciado pelo `uv` ou outro executavel equivalente.

### 2. Instalar as dependencias

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Executar a API

```powershell
.\.venv\Scripts\uvicorn.exe main:app --reload
```

### 4. Acessar a interface

Abra no navegador:

```text
http://127.0.0.1:8000/
```

### 5. Testar pelo cliente Python

Com a API em execucao:

```powershell
.\.venv\Scripts\python.exe test_client.py
```

## Banco de Dados

O projeto utiliza SQLite para armazenar o historico das operacoes. O banco e criado automaticamente quando a aplicacao inicia.

Por compatibilidade com o ambiente local, o arquivo SQLite e armazenado em um diretorio local do usuario fora da pasta sincronizada do projeto.

## Documentacao em LaTeX

O artigo da atividade esta disponivel em:

```text
docs/artigo.tex
```

Esse arquivo pode ser enviado ao Overleaf para gerar o PDF final solicitado pela disciplina.

## Como Subir no GitHub sem a Venv

O arquivo `.gitignore` ja foi configurado para ignorar:

- `.venv/`
- `__pycache__/`
- arquivos de banco local
- `node_modules/`

Passos sugeridos:

```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <URL_DO_SEU_REPOSITORIO>
git push -u origin main
```

## Fluxo da Aplicacao

- O usuario escolhe a operacao no `select`.
- O frontend envia os numeros para a API.
- O resultado aparece na tela.
- O historico tambem e carregado da API.

## Observacoes

- A pasta `.venv` nao deve ser enviada ao GitHub.
- O banco de dados local tambem nao deve ser versionado.
- O projeto foi estruturado para manter codigo, frontend e documentacao separados de forma simples e segura.
