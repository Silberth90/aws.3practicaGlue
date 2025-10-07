FROM amazonlinux:2

# Habilitar Java 11 y dependencias
RUN yum update -y && \
    amazon-linux-extras enable java-openjdk11 && \
    yum install -y \
        java-11-openjdk-devel \
        python39 \
        python3-pip \
        wget unzip tar gzip \
    && yum clean all

# Variables de entorno
ENV JAVA_HOME=/usr/lib/jvm/java-11-openjdk
ENV PATH=$JAVA_HOME/bin:$PATH
ENV SPARK_VERSION=3.3.0
ENV HADOOP_VERSION=3

# Instalar Spark
RUN wget https://archive.apache.org/dist/spark/spark-${SPARK_VERSION}/spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz \
    && tar -xvzf spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz -C /opt/ \
    && mv /opt/spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION} /opt/spark \
    && rm spark-${SPARK_VERSION}-bin-hadoop${HADOOP_VERSION}.tgz

ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH

# Instalar librerías Python
RUN pip3 install \
    pyspark==3.3.0 \
    pandas \
    boto3 \
    pyarrow \
    jupyterlab \
    psycopg2-binary \
    python-dotenv

# Asegurar que Spark vea los drivers JDBC
ENV SPARK_CLASSPATH=/app/jars/*

WORKDIR /app
COPY . .

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", "--NotebookApp.token=''", "--NotebookApp.password=''"]
