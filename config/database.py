from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker

url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="1234",
    host="127.0.0.1",
    port=5432,
    database="projeto_clinicadb"
)

engine = create_engine(
    url,
    client_encoding="utf8"
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

print("Conexão com o banco de dados estabelecida com sucesso!")