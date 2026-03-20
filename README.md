# Skill Demand Predictor 🚀

Sistema profesional de predicción de demanda de habilidades laborales basado en **Arquitectura Hexagonal**, Machine Learning y Procesamiento de Lenguaje Natural (NLP).

## 📋 Descripción
Este proyecto analiza vacantes de empleo para extraer habilidades clave y predecir su demanda futura mediante modelos de series temporales. Utiliza tecnologías modernas para garantizar escalabilidad, seguridad y mantenibilidad.

## 🏗️ Arquitectura
El proyecto sigue los principios de **Arquitectura Hexagonal (Ports & Adapters)**:
- **Domain**: Entidades de negocio, excepciones y puertos (interfaces).
- **Application**: Casos de uso y lógica de orquestación.
- **Adapters Inbound**: FastAPI (API REST), Streamlit (Dashboard).
- **Adapters Outbound**: PostgreSQL (Persistencia), Redis (Caché), spaCy (NLP), Scikit-learn/Prophet (ML).
- **Infrastructure**: Configuración global, Inyección de Dependencias (DI) y Seguridad.

## 🚀 Tecnologías Principales
- **Backend**: Python 3.11+, FastAPI, SQLAlchemy 2.0.
- **Base de Datos**: PostgreSQL (Producción), SQLite (Desarrollo).
- **ML/NLP**: spaCy, Scikit-learn, Facebook Prophet.
- **Caché**: Redis.
- **Migraciones**: Alembic.
- **Frontend**: Streamlit.

## ⚙️ Instalación y Configuración

### 1. Clonar el repositorio
```bash
git clone <url-del-repo>
cd Skill-Demand-Predictor-One
```

### 2. Configurar el Entorno Virtual
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate # Linux/Mac
pip install -e .[dev]
```

### 3. Configurar variables de entorno
Crea un archivo `.env` basado en el siguiente ejemplo:
```env
DATABASE_NAME="skill_demand"
DATABASE_USER="tu_usuario"
DATABASE_PASSWORD="tu_password"
DATABASE_HOST="localhost"
DATABASE_PORT="5432"
REDIS_HOST="localhost"
SECRET_KEY="tu_clave_secreta"
```

### 4. Ejecutar Migraciones
```bash
alembic upgrade head
```

## 🛠️ Ejecución
- **API**: `uvicorn src.adapters.inbound.api.main:create_app --factory --reload`
- **Dashboard**: `streamlit run src/adapters/inbound/dashboard/app.py`

## 🔐 Seguridad
La API utiliza **OAuth2 con JWT**. 
- Usuario por defecto: `admin`
- Contraseña por defecto: `admin`
- Endpoint de login: `/api/v1/auth/token`

## 🧪 Pruebas
```bash
pytest
```
Para pruebas de carga de NLP:
```bash
python tests/performance_test.py
```
