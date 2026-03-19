# Skill Demand Predictor

Sistema de predicción de demanda futura de habilidades laborales con arquitectura hexagonal, FastAPI, SQLAlchemy, NLP y forecasting reproducible.

## Arquitectura

- **Domain**: entidades, value objects, puertos y excepciones.
- **Application**: casos de uso orquestados por puertos y DTOs validados.
- **Adapters outbound**: persistencia SQLAlchemy, NLP con matching híbrido, adapters ML intercambiables y exportación.
- **Adapters inbound**: REST API FastAPI, scheduler APScheduler y dashboard Streamlit.
- **Infrastructure**: settings, ORM, logging y contenedor DI.

```text
Client -> Inbound Adapters -> Application Use Cases -> Domain Ports <- Outbound Adapters <- Infrastructure
```

## Principios SOLID

- **SRP**: servicios de preprocesamiento y evaluación separados de los casos de uso.
- **OCP**: `di_container.py` registra modelos en un diccionario extensible.
- **LSP**: los casos de uso consumen interfaces repositorio/ML/NLP, no implementaciones concretas.
- **ISP**: puertos específicos para postings, skills, predictions, NLP y modelos.
- **DIP**: `application/` depende de `domain/ports/` y el wiring se resuelve en infraestructura.

## Setup rápido

```bash
make setup
make test
make run
streamlit run src/adapters/inbound/dashboard/app.py
```

## Pipeline

```bash
make train
```

## Endpoints

- `POST /api/v1/postings/ingest`
- `GET /api/v1/skills`
- `GET /api/v1/skills/{id}/trend`
- `POST /api/v1/predictions/run`
- `GET /api/v1/predictions/{skill_id}`
- `GET /api/v1/reports/emerging`
- `GET /api/v1/reports/declining`
- `GET /api/v1/reports/export?format=csv|json`
