from functools import wraps
from flask import request, jsonify
from services.auth_service import AuthService

def auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization") #Pega o token enviado no request

        if not token:
            return jsonify({"error": "Token não enviado"}), 401

        #Decodifica o token
        data = AuthService.verificar_token(token) #Esse aquo decodifica o JWT e traz aquela lista: ID 1, email tal e role: Tutor tal

        if not data:
            return jsonify({"error": "Token inválido ou expirado"}), 401

        request.user = data
        return f(*args, **kwargs)

    return decorated