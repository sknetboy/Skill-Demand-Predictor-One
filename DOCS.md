# Registro de Mejoras y Cambios (DOCS.md) 📝

Este documento detalla las mejoras implementadas en el sistema **Skill Demand Predictor** para convertirlo en una solución profesional de grado de producción.

## 📅 Historial de Mejoras (Marzo 2026)

### 1. Migraciones de Base de Datos con Alembic 📦
**Problema**: El esquema se creaba manualmente con `Base.metadata.create_all`, lo cual no permitía evolucionar el esquema sin borrar datos.
**Solución**: 
- Configuración de **Alembic** como sistema de gestión de versiones de base de datos.
- Archivo [env.py](file:///c%3A/Users/Kabie/Desktop/Skill-Demand-Predictor-One/alembic/env.py) configurado para autodetectar cambios en los modelos ORM.
- Soporte para **PostgreSQL** y **SQLite** mediante URLs dinámicas en `config.py`.
- **Beneficio**: Cambios seguros en la base de datos sin pérdida de información.

### 2. Seguridad en la API con OAuth2 y JWT 🔐
**Problema**: La API de ingesta y predicciones no tenía protección, exponiendo los datos y los modelos de ML.
**Solución**:
- Implementación de un sistema de autenticación basado en **JSON Web Tokens (JWT)**.
- Creación de [security.py](file:///c%3A/Users/Kabie/Desktop/Skill-Demand-Predictor-One/src/infrastructure/security.py) para manejo de tokens y hash de contraseñas (bcrypt).
- Nuevo [auth_router.py](file:///c%3A/Users/Kabie/Desktop/Skill-Demand-Predictor-One/src/adapters/inbound/api/routers/auth_router.py) para obtener tokens de acceso.
- **Protección**: Endpoints críticos ahora requieren una cabecera `Authorization: Bearer <token>`.

### 3. Validación y Limpieza de Datos en ML 🧠
**Problema**: Las predicciones podían verse afectadas por datos incompletos o valores atípicos (outliers).
**Solución**:
- En [sklearn_model_adapter.py](file:///c%3A/Users/Kabie/Desktop/Skill-Demand-Predictor-One/src/adapters/outbound/ml/sklearn_model_adapter.py), se añadió:
    - **Imputación**: Relleno de valores nulos mediante la media.
    - **Isolation Forest**: Detección automática y suavizado de valores atípicos.
- **Beneficio**: Modelos de predicción más estables y precisos.

### 4. Capa de Caché con Redis 🚀
**Problema**: Las predicciones y el procesamiento de NLP son costosos en términos de tiempo y recursos.
**Solución**:
- Implementación de un adaptador de caché en [redis_cache_adapter.py](file:///c%3A/Users/Kabie/Desktop/Skill-Demand-Predictor-One/src/adapters/outbound/persistence/redis_cache_adapter.py).
- Integración en el [predictions_router.py](file:///c%3A/Users/Kabie/Desktop/Skill-Demand-Predictor-One/src/adapters/inbound/api/routers/predictions_router.py) para cachear resultados frecuentes.
- **Beneficio**: Reducción drástica del tiempo de carga en el dashboard y menor carga en el servidor.

### 5. Contenerización Multi-stage 🐳
**Problema**: El Dockerfile original generaba imágenes pesadas y con herramientas de desarrollo innecesarias en producción.
**Solución**:
- Nuevo [Dockerfile](file:///c%3A/Users/Kabie/Desktop/Skill-Demand-Predictor-One/docker/Dockerfile) optimizado.
- Etapa de **Build** para compilar dependencias y descargar modelos de spaCy.
- Etapa de **Runtime** ligera con solo lo necesario para la ejecución.
- **Beneficio**: Despliegues más rápidos y seguros.

### 6. Pruebas de Rendimiento y Carga 📊
**Problema**: No se conocía el límite de procesamiento del motor de NLP.
**Solución**:
- Creación de [performance_test.py](file:///c%3A/Users/Kabie/Desktop/Skill-Demand-Predictor-One/tests/performance_test.py).
- Mediciones de tiempo total, tiempo promedio por vacante y capacidad estimada por hora.
- **Beneficio**: Permite dimensionar correctamente los recursos del servidor.

---
**Nota Técnica**: Todos los cambios se realizaron respetando la **Arquitectura Hexagonal** y los principios **SOLID**.
