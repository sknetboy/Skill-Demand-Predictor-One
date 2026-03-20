# Etapa 1: Constructor (Build stage)
FROM python:3.11-slim as builder

WORKDIR /app

# Instalar dependencias del sistema necesarias para compilar algunos paquetes python
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copiar archivos de configuración de dependencias
COPY pyproject.toml README.md ./

# Instalar dependencias en un directorio de usuario para facilitar la copia
RUN pip install --upgrade pip && \
    pip install --no-cache-dir --user .

# Descargar el modelo de spaCy en la etapa de construcción
RUN python -m spacy download en_core_web_sm

# Etapa 2: Producción (Runtime stage)
FROM python:3.11-slim

WORKDIR /app

# Instalar solo las librerías compartidas necesarias (como libpq para psycopg)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 \
    && rm -rf /var/lib/apt/lists/*

# Copiar dependencias instaladas desde la etapa de construcción
COPY --from=builder /root/.local /root/.local
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages

# Asegurar que el path incluya el directorio de scripts de usuario
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1

# Copiar solo el código fuente necesario
COPY src ./src
# Copiar configuración de Alembic
COPY alembic.ini ./
COPY alembic ./alembic

# Exponer puertos para API y Streamlit
EXPOSE 8000
EXPOSE 8501

# Comando por defecto (API)
CMD ["uvicorn", "src.adapters.inbound.api.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
