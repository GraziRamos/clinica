from sqlalchemy import Column, Integer, String, ForeignKey
from config.database import Base

class Animal(Base):
    __tablename__ = "animais"

    id = Column(Integer, primary_key=True, index=True)
    Nome = Column(String, nullable=False)
    Especie = Column(String)
    Idade = Column(Integer)

    tutor_id = Column(Integer, ForeignKey("tutores.id"))