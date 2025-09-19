# Daily Diet FlaskAPI

API REST em Flask para gerenciamento de usuários e refeições, com autenticação, roles (user/admin) e SQLite como banco de dados.

Repositório: [https://github.com/ewillcode/Daily-Diet-FlaskAPI](https://github.com/ewillcode/Daily-Diet-FlaskAPI)

## Funcionalidades

- Cadastro e login de usuários.
- Diferenciação de papéis (`user` e `admin`).
- Usuários podem criar, listar, editar e apagar suas próprias refeições.
- Admin pode gerenciar todos os usuários e refeições.
- Respostas em JSON, pronto para API REST.
- Controle de dieta nas refeições (`dentro_dieta`: true/false).
- Datas gravadas no horário de Brasília (`America/Sao_Paulo`).

## Estrutura do projeto

Daily-Diet-FlaskAPI/
├─ app.py
├─ models.py
├─ routes.py
├─ instance/
│ └─ database.db # ignorado no git
├─ requirements.txt
└─ .gitignore

bash
Copiar código

## Instalação

1. Clonar o repositório:

git clone https://github.com/ewillcode/Daily-Diet-FlaskAPI.git
cd Daily-Diet-FlaskAPI
Criar e ativar ambiente virtual:

python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
Instalar dependências:


pip install -r requirements.txt
Configuração inicial
Criar o banco de dados e o usuário admin:

python criar_admin.py
Usuário admin padrão:

username: admin
password: 123
Ou usar o Flask shell:

flask shell
>>> from app import db, User
>>> with app.app_context():
...     db.create_all()
...     admin = User(username="admin", password="123", role="admin")
...     db.session.add(admin)
...     db.session.commit()
Rotas principais (API JSON)
Método	Rota	Descrição
POST	/login	Faz login do usuário
GET	/logout	Faz logout
POST	/criar_usuario	Cria novo usuário (admin apenas)
POST	/criar_refeicao	Cria uma nova refeição para o usuário logado
GET	/refeicoes	Lista todas as refeições do usuário (admin vê todas)
GET	/refeicao/<id>	Lista uma refeição específica
PUT	/refeicao/<id>	Edita uma refeição (admin pode qualquer uma)
DELETE	/refeicao/<id>	Apaga uma refeição (admin pode qualquer uma)

Todas as rotas de criação/edição/deleção exigem estar logado.

.gitignore
Banco database.db é ignorado para não enviar dados sensíveis.

Ambientes virtuais e cache do Python também são ignorados.

Executando a aplicação

flask run
A API estará disponível em:

http://127.0.0.1:5000/

Observações
Senha do admin padrão é 123, troque imediatamente em produção.

- Datas das refeições são registradas automaticamente no horário UTC no momento da criação.

Projeto ideal para aprendizado de Flask, SQLAlchemy, login e roles.
