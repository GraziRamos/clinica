from config.database import SessionLocal
from models.tutor import Tutor

class TutorService:

    @staticmethod
    def create_tutor(data):
        db = SessionLocal()

        novo_tutor = Tutor(
            nome=data["nome"],
            telefone=data["telefone"],
            email=data["email"]
        )

        db.add(novo_tutor)
        db.commit()
        db.refresh(novo_tutor)

        db.close()
        return novo_tutor


    @staticmethod
    def list_tutores():
        db = SessionLocal()

        tutores = db.query(Tutor).all()

        db.close()
        return tutores

    @staticmethod
    def get_tutor(tutor_id):
        db = SessionLocal()

        tutor = db.query(Tutor).filter(Tutor.id == tutor_id).first()

        db.close()
        return tutor

    @staticmethod
    def update_tutor(tutor_id, data):
        db = SessionLocal()

        tutor = db.query(Tutor).filter(Tutor.id == tutor_id).first()

        if tutor:
            tutor.nome = data["nome"]
            tutor.telefone = data["telefone"]
            tutor.email = data["email"]

            db.commit()
            db.refresh(tutor)

        db.close()
        return tutor

    @staticmethod
    def delete_tutor(tutor_id):
        db = SessionLocal()

        tutor = db.query(Tutor).filter(Tutor.id == tutor_id).first()

        if tutor:
            db.delete(tutor)
            db.commit()

        db.close()
        return tutor