
# ==========================================================
# 1. Importación de librerías
# ==========================================================
import os
import psycopg2
from dotenv import load_dotenv

# ==========================================================
# 2. Cargar archivo .env
# ==========================================================
load_dotenv(dotenv_path="/app/.env")

# ==========================================================
# 3. Conexión y creación de cursor
# ==========================================================
conn = psycopg2.connect(
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT"),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)
cur = conn.cursor()

# ==========================================================
# 4. Probar conexión
# ==========================================================
cur.execute("SELECT version();")
print(cur.fetchone())

# ==========================================================
# 5. Crear tabla si no existe
# ==========================================================
cur.execute("""
CREATE TABLE IF NOT EXISTS pacientes_bronce (
    id INTEGER PRIMARY KEY,
    nombre VARCHAR(50),
    edad INT,
    obra_social VARCHAR(50),
    fecha_turno DATE
);
""")

# ==========================================================
# 6. Confirmar cambios y cerrar conexión
# ==========================================================
conn.commit()
cur.close()
conn.close()

print("Tabla creada correctamente en PostgreSQL")


