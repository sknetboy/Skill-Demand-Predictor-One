PYTHON ?= python3
PIP ?= $(PYTHON) -m pip

setup:
	$(PIP) install -e .[dev]

train:
	$(PYTHON) -m src.application.use_cases.train_prediction_model

test:
	pytest --cov=src --cov-report=term-missing

lint:
	ruff check src tests

run:
	uvicorn src.adapters.inbound.api.main:create_app --factory --reload --host 0.0.0.0 --port 8000
