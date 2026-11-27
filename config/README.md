# GameHub — API de Gerenciamento de Jogos

## Sobre o projeto

O GameHub é uma aplicação desenvolvida em Python utilizando Django, com o objetivo de gerenciar uma coleção de jogos.

O projeto permite cadastrar, listar, consultar, atualizar e excluir jogos por meio de uma API REST, além de oferecer uma interface web para interagir com essas funcionalidades.

## Tecnologias utilizadas

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript
- Fetch API

## Dados dos jogos

Cada jogo possui os seguintes campos:

- **ID:** identificador do jogo.
- **Nome:** nome do jogo.
- **Plataforma:** plataforma em que o jogo está disponível.
- **Ano:** ano de lançamento.
- **Zerado:** informa se o jogo foi concluído.

## Como executar o projeto

1. Clone o repositório:

   `git clone LINK_DO_REPOSITORIO`

2. Entre na pasta do projeto:

   `cd GameHub`

3. Crie um ambiente virtual:

   `python -m venv venv`

4. Ative o ambiente virtual no Windows:

   `venv\Scripts\activate`

5. Instale as dependências:

   `pip install -r requirements.txt`

6. Execute as migrações:

   `python manage.py migrate`

7. Inicie o servidor:

   `python manage.py runserver`

8. Acesse a aplicação:

   `http://127.0.0.1:8000/`

## Painel administrativo

O Django Admin pode ser acessado pelo endereço:

`http://127.0.0.1:8000/admin/`

Usuário de teste: `admin`

Senha de teste: **[PREENCHER COM A SENHA DO ADMIN]**

O banco de dados SQLite está incluído no repositório e contém registros de teste.

## Rotas da API

| Método | Rota | Descrição | Respostas |
|---|---|---|---|
| GET | `/api/itens/` | Lista todos os jogos | 200 |
| POST | `/api/itens/` | Cadastra um jogo | 201, 400 |
| GET | `/api/itens/<id>/` | Consulta um jogo | 200, 404 |
| PUT | `/api/itens/<id>/` | Atualiza um jogo | 200, 400, 404 |
| DELETE | `/api/itens/<id>/` | Exclui um jogo | 204, 404 |

## Interface web

A página inicial permite:

- Visualizar os jogos cadastrados.
- Cadastrar novos jogos.
- Editar jogos existentes.
- Excluir jogos.
- Exibir mensagens de erro e confirmação.

As operações são realizadas utilizando JavaScript e Fetch API, sem necessidade de recarregar a página.

