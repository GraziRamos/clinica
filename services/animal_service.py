from models.animal import Animal

class AnimalService:

    @staticmethod
    def criar_animal(db, data, user):
        animal = Animal(
            Nome=data["Nome"],
            Especie=data["Especie"],
            user_id=user["id"] #Conecta animal = pertence = Usuário
        )

        db.add(animal)
        db.commit()
        db.refresh(animal)

        return animal

    @staticmethod
    def listar_animais(db, user):

        #ADM vê tudo
        if user["role"] == "ADM":
            return db.query(Animal).all() #vê tudo
        
        #Veterinario vê tudo
        elif user["role"] == "VETERINARIO":
            return db.query(Animal).all() #tbm
        
        #Tutor vê só os próprios pets
        elif user["role"] == "TUTOR":
            return db.query(Animal).filter(
                Animal.user_id == user["id"]
            ).all()

        return []
    
    @staticmethod
    def deletar_animal(db, animal_id, user):

        animal = db.query(Animal).filter(Animal.id == animal_id).first() #Busca o animal

        if not animal: #Se não existir = erro
            return "NAO_ENCONTRADO"

        # 👑 ADM pode tudo
        if user["role"] == "ADM":
            pass

        # 🩺 VETERINARIO pode deletar qualquer um
        elif user["role"] == "VETERINARIO":
            pass

        # 🐶 TUTOR só pode deletar o próprio
        elif user["role"] == "TUTOR":
            if animal.user_id != user["id"]:
                return "SEM_PERMISSAO"

        else:
            return "SEM_PERMISSAO"

        db.delete(animal)
        db.commit()

        return "OK"
    
    