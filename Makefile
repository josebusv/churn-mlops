# ================================
#      M L O P S   M A K E F I L E
# ================================

# Variables
PYTHON = ./.venv/Scripts/python.exe

RAW_DIR = data/raw
PROCESSED_DIR = data/processed

# -------------------------
#     REGLAS PRINCIPALES
# -------------------------

## Ejecuta pipeline de creación de dataset
data:
	$(PYTHON) src/data/make_dataset.py --raw_dir $(RAW_DIR) --processed_dir $(PROCESSED_DIR)

## Entrena el modelo (train.py se crea más adelante)
train:
	$(PYTHON) src/models/train.py

## Ejecuta tests unitarios
test:
	$(PYTHON) -m pytest -q

## Levanta el API de inferencia
api:
	$(PYTHON) -m uvicorn src.api.app:app --reload --port 8000

## Limpia artefactos
clean:
	rm -rf __pycache__ */__pycache__ *.pyc data/processed/*.csv

## Ayuda
help:
	@echo "Comandos disponibles:"
	@echo "  make data       - Ejecuta el pipeline de datos"
	@echo "  make train      - Ejecuta el entrenamiento del modelo"
	@echo "  make test       - Ejecuta los tests"
	@echo "  make api        - Inicia la API con Uvicorn"
	@echo "  make clean      - Limpia archivos temporales"
	@echo "  make help       - Muestra esta ayuda"
