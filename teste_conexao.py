#import psycopg2

#conn = psycopg2.connect(
#    dbname="projeto_clinicadb",
#    user="postgres",
#    password="1234",
#    host="127.0.0.1",
#    port=5432
#)

#print("Conectou com sucesso!")

import psycopg

conn = psycopg.connect(
    "dbname=projeto_clinicadb user=postgres password=1234 host=127.0.0.1 port=5432"
)

print("Conectou com sucesso!")