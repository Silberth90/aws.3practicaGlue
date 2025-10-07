🐘 Glue Local + Postgres + Spark

Este proyecto levanta un entorno de Spark local con soporte para conexión a PostgreSQL en contenedores Docker.

📦 Requisitos

Docker & Docker Compose

Python 3.10+

wget o curl instalados

⚙️ Instalación

Descargar el driver JDBC de PostgreSQL

# Con wget
wget -P ./jars https://jdbc.postgresql.org/download/postgresql-42.7.4.jar

# O con curl
curl -L -o ./jars/postgresql-42.7.4.jar https://jdbc.postgresql.org/download/postgresql-42.7.4.jar


Levantar el entorno Docker

docker-compose up -d


Acceder a Jupyter Notebook

http://localhost:8888


Actualizar dependencias en Jupyter

pip install --upgrade ipykernel jupyter



Qué cambia cuando pases a AWS real

En vez de /app/data/... → usás S3 (s3://...).

En vez de postgres → usás el endpoint de RDS/Aurora.

Tenés que subir el JAR JDBC a S3 y usar --extra-jars.

Si es un Job Spark → agregar el job.commit() al final.