from flask import Flask, jsonify, render_template_string, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import os
from datetime import datetime, timezone

app = Flask(__name__)
app.secret_key = "segredo_super_simples"

# Define o caminho da pasta instance e do arquivo database.db
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(app.instance_path, "database.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app) # inicia o FlaskLogin
login_manager.login_view = 'login' # define a rota de login


# --------- MODELOS PARA OS BANCOS DE DADOS
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(10), default="user")  # user ou admin
    refeicoes = db.relationship("Refeicao", backref="usuario", lazy=True)

class Refeicao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150), nullable=False)
    descricao = db.Column(db.String(250))
    data_hora = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc)) # vai pegar a data e hora do momento de criação do registro
    dentro_dieta = db.Column(db.Boolean, default=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

with app.app_context():
    db.create_all()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

# --------- ROTAS
@app.route("/login", methods = ['POST']) # ROTA DE LOGIN
def login():
    username = request.json.get("username")
    password = request.json.get("password")
    user = User.query.filter_by(username=username).first()
    
    if user and user.password == password:
        login_user(user)
        return jsonify({
            "message": "Login realizado com sucesso!",
            "user": {
                "id": user.id,
                "username": user.username,
                "role": user.role
            }
        })
    
    return jsonify({"error": "Credenciais inválidas"}), 401

@app.route('/logout', methods=["GET"]) # ROTA DE LOGOUT
@login_required
def logout():
    logout_user()
    return jsonify({"message": "Logout realizado com sucesso!"})

@app.route("/criar_usuario", methods=["POST"]) # ROTA PARA CRIAR USUÁRIOS (APENAS ADMIN)
@login_required
def criar_usuario():
    if current_user.role != "admin":
        return jsonify({"error": "Apenas administradores podem criar usuários"}), 403
    
    data = request.json
    nome = data.get("username")
    senha = data.get("password")
    role = data.get("role", "user")

    if User.query.filter_by(username=nome).first():
        return jsonify({"error": "Usuário já existe!"}), 400
    
    novo = User(username=nome, password=senha, role=role)
    db.session.add(novo)
    db.session.commit()
    
    return jsonify({"message": f"Usuário {nome} criado com role={role}"}), 201

@app.route("/criar_refeicao", methods=["POST"]) # ROTA PARA REGISTRAR REFEIÇÕES
@login_required
def criar_refeicao():
    data = request.json  # pega os dados enviados no corpo do POST (JSON)

    nome = data.get("nome")
    descricao = data.get("descricao")
    dentro_dieta = data.get("dentro_dieta", True)  # se não mandar, assume True

    if not nome:
        return jsonify({"error": "Campo 'nome' é obrigatório"}), 400

    refeicao = Refeicao(
        nome=nome,
        descricao=descricao,
        dentro_dieta=dentro_dieta,
        user_id=current_user.id
    )

    db.session.add(refeicao)
    db.session.commit()

    return jsonify({
        "message": "Refeição criada com sucesso",
        "refeicao": {
            "id": refeicao.id,
            "nome": refeicao.nome,
            "descricao": refeicao.descricao,
            "data_hora": refeicao.data_hora.strftime("%d/%m/%Y %H:%M"),
            "dentro_dieta": refeicao.dentro_dieta,
            "user_id": refeicao.user_id
        }
    }), 201
   
@app.route("/refeicao/<int:id>", methods=["PUT"]) # ROTA PARA EDITAR UMA REFEIÇÃO (PELO SEU ID)
@login_required
def editar_refeicao(id):
    refeicao = Refeicao.query.get_or_404(id) # Se não for informado ID, já retorna erro 404

    # Apenas admin ou dono da refeição podem editar
    if current_user.role != "admin" and refeicao.user_id != current_user.id:
        return jsonify({"error": "Acesso negado"}), 403

    data = request.json
    refeicao.nome = data.get("nome", refeicao.nome) # se não definir um novo, permanece o que já era
    refeicao.descricao = data.get("descricao", refeicao.descricao)
    refeicao.dentro_dieta = data.get("dentro_dieta", refeicao.dentro_dieta)

    db.session.commit()

    return jsonify({
        "message": "Refeição atualizada",
        "refeicao": {
            "id": refeicao.id,
            "nome": refeicao.nome,
            "descricao": refeicao.descricao,
            "data_hora": refeicao.data_hora.strftime("%d/%m/%Y %H:%M"),
            "dentro_dieta": refeicao.dentro_dieta,
            "user_id": refeicao.user_id
        }
    })

@app.route("/refeicao/<int:id>", methods=["DELETE"]) # ROTA PARA REMOVER UMA REFEIÇÃO (POR ID)
@login_required
def apagar_refeicao(id):
    refeicao = Refeicao.query.get_or_404(id)

    # Apenas admin ou dono da refeição podem apagar
    if current_user.role != "admin" and refeicao.user_id != current_user.id:
        return jsonify({"error": "Acesso negado"}), 403

    db.session.delete(refeicao)
    db.session.commit()
    return jsonify({"message": f"Refeição {id} apagada"})

@app.route("/refeicao/<int:id>", methods=["GET"]) # ROTA PARA LISTAR UMA ÚNICA REFEIÇÃO (POR ID)
@login_required
def listar_refeicao(id):
    refeicao = Refeicao.query.get_or_404(id)

    if current_user.role != "admin" and refeicao.user_id != current_user.id:
        return jsonify({"error": "Acesso negado"}), 403

    return jsonify({
        "id": refeicao.id,
        "nome": refeicao.nome,
        "descricao": refeicao.descricao,
        "data_hora": refeicao.data_hora.strftime("%d/%m/%Y %H:%M"),
        "dentro_dieta": refeicao.dentro_dieta,
        "user_id": refeicao.user_id
    })

@app.route("/refeicoes", methods=["GET"]) # ROTA PARA LISTAR TODAS AS REFEIÇÕES (SE ADMIN, VEM TUDO; SE USER, VEM TODAS DO CURRENT_USER)
@login_required
def listar_refeicoes():
    if current_user.role == "admin":
        refeicoes = Refeicao.query.all()
    else:
        refeicoes = Refeicao.query.filter_by(user_id=current_user.id).all()

    refeicoes_json = [
        {
            "id": r.id,
            "nome": r.nome,
            "descricao": r.descricao,
            "data_hora": r.data_hora.strftime("%d/%m/%Y %H:%M"),
            "dentro_dieta": r.dentro_dieta,
            "user_id": r.user_id
        }
        for r in refeicoes # looping para percorrer todos os itens da lista
    ]
    return jsonify(refeicoes_json)

if __name__ == '__main__':
    app.run(debug=True)