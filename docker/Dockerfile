FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
COPY tests ./tests
RUN pip install --upgrade pip && pip install -e .[dev]
CMD ["uvicorn", "src.adapters.inbound.api.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
