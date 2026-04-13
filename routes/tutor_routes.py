from flask import Blueprint, request, jsonify
from services.tutor_service import TutorService

tutor_routes = Blueprint("tutor_routes", __name__)

@tutor_routes.route("/tutores", methods=["POST"])
def create_tutor():
    data = request.json
    tutor = TutorService.create_tutor(data)

    return jsonify({
        "id": tutor.id,
        "nome": tutor.nome
    })

@tutor_routes.route("/tutores", methods=["GET"])
def list_tutores():
    tutores = TutorService.list_tutores()

    return jsonify([
        {
            "id": t.id,
            "nome": t.nome
        } for t in tutores
    ])


@tutor_routes.route("/tutores/<int:id>", methods=["GET"])
def get_tutor(id):
    tutor = TutorService.get_tutor(id)

    if not tutor:
        return jsonify({"erro": "Tutor não encontrado"}), 404

    return jsonify({
        "id": tutor.id,
        "nome": tutor.nome
    })

@tutor_routes.route("/tutores/<int:id>", methods=["PUT"])
def update_tutor(id):
    data = request.json
    tutor = TutorService.update_tutor(id, data)

    return jsonify({"mensagem": "Atualizado"})

@tutor_routes.route("/tutores/<int:id>", methods=["DELETE"])
def delete_tutor(id):
    TutorService.delete_tutor(id)

    return jsonify({"mensagem": "Deletado"})
