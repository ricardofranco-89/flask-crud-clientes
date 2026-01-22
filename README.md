# Flask CRUD - Clientes

Projeto CRUD (Create, Read, Update, Delete) desenvolvido com **Flask** e **SQLite**, com foco em boas práticas, organização de código e uso de variáveis de ambiente.

## Funcionalidades

- Cadastro de clientes (nome e e-mail)
- Listagem de clientes
- Edição de clientes
- Exclusão de clientes
- Persistência de dados com SQLite
- Uso de variável de ambiente para SECRET_KEY

## Tecnologias utilizadas

- Python
- Flask
- SQLite
- HTML (Jinja2 Templates)
- python-dotenv

## Estrutura do projeto

CRUD flask/
│
├── CRUD.py
├── database.py
├── requirements.txt
├── .gitignore
├── templates/
│ ├── index.html
│ ├── clientes.html
│ └── editar.html



## Como executar o projeto

### Clonar o repositório
git clone https://github.com/seu-usuario/seu-repositorio.git


### Criar ambiente virtual
python -m venv .venv

### Ativar o ambiente virtual (Windows)
.venv\Scripts\activate


### Instalar dependências
pip install -r requirements.txt


### Criar arquivo .env
SECRET_KEY=sua_chave_secreta_aqui


### Executar a aplicação
python CRUD.py


Acesse no navegador:
http://127.0.0.1:5000
