
# ==========================================================
# 1. Importación de librerías
# ==========================================================
from pyspark.sql import SparkSession

# ==========================================================
# 2. Crear sesión de Spark
# ==========================================================
spark = SparkSession.builder \
    .appName("GlueLocal") \
    .config("spark.jars", "/app/jars/postgresql-42.7.4.jar") \
    .getOrCreate()

print("Versión Spark:", spark.version)

# ==========================================================
# 3. Configuración de conexión JDBC a PostgreSQL
# ==========================================================
jdbc_url = "jdbc:postgresql://postgres:5432/mydb"
connection_properties = {
    "user": "admin",
    "password": "admin",
    "driver": "org.postgresql.Driver"
}


# ==========================================================
# 4. Lectura del CSV en Spark
# ==========================================================
df = (
    spark.read
    .option("header", True)        # Primera fila como encabezado
    .option("inferSchema", True)   # Inferir tipos de columnas
    .csv("/app/data/pacientesBronce.csv")
)

# Mostrar preview y esquema
df.show(5)
df.printSchema()

# ==========================================================
# 5. Escritura del DataFrame en PostgreSQL
# ==========================================================
df.write.jdbc(
    url=jdbc_url,
    table="pacientes_bronce",
    mode="overwrite",   # "append" para insertar, "overwrite" para reemplazar
    properties=connection_properties
)

print("Datos cargados en Postgres")


