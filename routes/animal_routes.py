from flask import Blueprint, request, jsonify
from config.database import SessionLocal
from models.animal import Animal
from services.auth_required import auth_required
from services.animal_service import AnimalService

animal_bp = Blueprint("animal", __name__)

@animal_bp.route("/animal", methods=["POST"])
@auth_required
def create_animal():
    db = SessionLocal()
    data = request.json
    user = request.user

    #Regra de permissão
    if user["role"] not in ["ADM", "VETERINARIO", "TUTOR"]:
        return jsonify({"error": "Sem permissão"}), 403
    
    animal = AnimalService.criar_animal(db, data, user)

    return jsonify({"message": "Animal criado!"})

@animal_bp.route("/animal", methods=["GET"])
@auth_required
def list_animals():
    db= SessionLocal()
    user = request.user

    animals = AnimalService.listar_animais(db,user)

    if user["role"] == "ADM":
        animals = db.query(Animal).all()
    
    elif user["role"] == "VETERINARIO":
        animals = db.query(Animal).all()
    
    elif user["role"] == "TUTOR":
        animals = db.query(Animal).filter(
            Animal.user_id == user["id"]
        ).all()
    
    else:
        return jsonify({"error": "Sem permissão"}), 403
    
    return jsonify([
        {"id": a.id, "Nome": a.Nome, "Especie": a.Especie}
        for a in animals
    ])

@animal_bp.route("/animal/<int:id>", methods=["DELETE"])
@auth_required
def delete_animal(id):
    db = SessionLocal()
    user = request.user

    result = AnimalService.deletar_animal(db, id, user)

    if result == "SEM_PERMISSAO":
        return jsonify({"error": "Sem permissão"}), 403

    if result == "NAO_ENCONTRADO":
        return jsonify({"error": "Animal não encontrado"}), 404

    return jsonify({"mensagem": "Animal deletado!"})