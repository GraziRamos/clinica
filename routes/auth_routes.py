from flask import Blueprint, request, jsonify
from config.database import SessionLocal
from models.user import User
from services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__)

# 🔹 ROTA DE CADASTRO
@auth_bp.route("/register", methods=["POST"])
def register():
    db = SessionLocal()
    data = request.get_json()

    # 🔍 verifica se já existe usuário
    existing_user = db.query(User).filter(User.email == data["email"]).first()
    if existing_user:
        return jsonify({"error": "Email já cadastrado!"}), 400

    user = User(
        email=data["email"],
        password=AuthService.hash_password(data["password"]),
        role=data.get("role", "USER")
    )

    db.add(user)
    db.commit()

    return jsonify({"msg": "Usuário criado com sucesso!"})


# 🔹 ROTA DE LOGIN
@auth_bp.route("/login", methods=["POST"])
def login():
    db = SessionLocal()
    data = request.get_json()

    user = db.query(User).filter(
        User.email == data["email"]
    ).first()

    if not user:
        return jsonify({"error": "Usuário não encontrado!"}), 401

    if user.password != AuthService.hash_password(data["password"]):
        return jsonify({"error": "Senha inválida!"}), 401

    token = AuthService.gerar_token(user)

    return jsonify({
        "token": token,
        "role": user.role
    })
