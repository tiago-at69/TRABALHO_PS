import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()
url=os.getenv("DATABASE_URL","postgresql://postgres:postgres@localhost:5432/vago_sistema_ps")
conn=psycopg2.connect(url.replace("+psycopg2",""))
try:
    with conn.cursor() as cur:
        with open("database/create_database.sql",encoding="utf-8") as f:
            cur.execute(f.read())
    conn.commit()
    print("Banco, tabelas, índices e funções criados com sucesso.")
finally:
    conn.close()
