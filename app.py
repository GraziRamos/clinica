import os
os.environ["PYTHONIOENCODING"] = "utf-8"

from flask import Flask
from config.database import engine, Base
from models.user import User

from routes.auth_routes import auth_bp
from routes.tutor_routes import tutor_routes
from routes.animal_routes import animal_bp

app = Flask(__name__)

Base.metadata.create_all(bind=engine)

app.register_blueprint(auth_bp)
app.register_blueprint(tutor_routes)
app.register_blueprint(animal_bp)

print("Tabelas criadas com sucesso!")

if __name__ == "__main__":
    app.run(debug=True)

#from flask import Flask, request, jsonify
#from config.database import engine, Base, SessionLocal

#from routes.auth_routes import auth_bp
#from routes.tutor_routes import tutor_routes
#from routes.animal_routes import animal_bp
#from models.user import User
#from models.animal import Animal
#from models.tutor import Tutor

#app = Flask(__name__)

#Base.metadata.create_all(bind=engine)

#app.register_blueprint(auth_bp)
#app.register_blueprint(animal_bp)
#app.register_blueprint(tutor_routes)

#print("Tabelas criadas com Sucessooo!")

# rodar servidor
#if __name__ == "__main__":
#    app.run(debug=True)

# 🔹 Criar Tutor
#@app.route("/tutores", methods=["POST"])
#def criar_tutor():
#    db = SessionLocal()
#    
#    dados = request.get_json()

#    novo_tutor = Tutor(
#        nome=dados["nome"],
#        telefone=dados.get("telefone"),
#        email=dados.get("email")
 #   )

#    db.add(novo_tutor)
#    db.commit()
#    db.refresh(novo_tutor)

#    return jsonify({"id": novo_tutor.id, "nome": novo_tutor.nome})

# 🔹 Listar Tutores
#@app.route("/tutores", methods=["GET"])
#def listar_tutores():
#    db = SessionLocal()
    
#    tutores = db.query(Tutor).all()

#    resultado = []
#    for t in tutores:
#        resultado.append({
#            "id": t.id,
#            "nome": t.nome,
#            "telefone": t.telefone,
#            "email": t.email
#        })

#    return jsonify(resultado)

# 🔹 Criar Animal
#@app.route("/animais", methods=["POST"])
#def criar_animal():
#    db = SessionLocal()

#    dados = request.get_json()

#    novo_animal = Animal(
#        nome=dados["nome"],
#        especie=dados.get("especie"),
#        idade=dados.get("idade"),
#        tutor_id=dados["tutor_id"]
#    )

#    db.add(novo_animal)
#    db.commit()
#    db.refresh(novo_animal)

#    return jsonify({"id": novo_animal.id, "nome": novo_animal.nome})

# 🔹 Listar Animais
#@app.route("/animais", methods=["GET"])
#def listar_animais():
#    db = SessionLocal()

#    animais = db.query(Animal).all()

#    resultado = []
#    for a in animais:
#        resultado.append({
#            "id": a.id,
#            "nome": a.nome,
#            "especie": a.especie,
#            "idade": a.idade,
#            "tutor_id": a.tutor_id
#        })

#    return jsonify(resultado)

