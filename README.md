# Daily Diet Flask API

API para controle de refeições e usuários, desenvolvida com Flask, Flask-SQLAlchemy e Flask-Login.

## Funcionalidades

- Cadastro e autenticação de usuários (admin e user)
- Registro, edição, exclusão e listagem de refeições
- Controle de acesso por papel (admin pode criar usuários e gerenciar todas as refeições)
- Banco de dados SQLite

## Estrutura

- `app.py`: Código principal da API, modelos, rotas e autenticação
- `database.py`: Instância do SQLAlchemy
- `instance/database.db`: Banco de dados SQLite
- `.gitignore`: Arquivos e pastas ignorados pelo Git

## Instalação

1. Clone o repositório:
   ```sh
   git clone https://github.com/ewillcode/Daily-Diet-FlaskAPI.git
   cd Daily-Diet-FlaskAPI
   ```

2. Crie e ative um ambiente virtual:
   ```sh
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

3. Instale as dependências:
   ```sh
   pip install flask flask_sqlalchemy flask_login
   ```

## Uso

1. Execute o projeto:
   ```sh
   python app.py
   ```

2. Acesse as rotas via ferramentas como Postman ou cURL.

## Principais Endpoints

- `POST /login`: Login do usuário
- `GET /logout`: Logout
- `POST /criar_usuario`: Criação de usuário (apenas admin)
- `POST /criar_refeicao`: Registrar refeição
- `PUT /refeicao/<id>`: Editar refeição
- `DELETE /refeicao/<id>`: Remover refeição
- `GET /refeicao/<id>`: Detalhes de uma refeição
- `GET /refeicoes`: Listar refeições

## Observações

- O banco de dados é criado automaticamente na pasta `instance/`.
- Senhas são armazenadas em texto puro (apenas para fins didáticos, não recomendado em produção).
- Para criar usuários, é necessário estar autenticado como admin.

---

Projeto desenvolvido por [ewillcode](https://github.com/ewillcode)
