# Intelligent Order Assistant UI

Frontend administrativo desarrollado con Streamlit para consumir la API de Intelligent Order Assistant.

La aplicación permite interactuar con los servicios del backend FastAPI mediante una interfaz web.

## Requisitos

- Python 3.12
- Poetry
- Backend FastAPI de Intelligent Order Assistant en ejecución

## Instalación

Clona el repositorio y accede a su directorio:

```bash
cd intelligent-order-assistant-ui
```

Instala las dependencias:

```bash
poetry install
```

## Configuración

Crea el archivo `.env` a partir de la plantilla:

```bash
cp .env.example .env
```

Configura las variables de entorno según tu instalación:

| Variable | Descripción | Valor predeterminado |
|---|---|---|
| `API_BASE_URL` | URL base del backend FastAPI | `http://localhost:8000` |
| `API_TIMEOUT` | Tiempo máximo de espera de las peticiones HTTP, en segundos | `30` |

## Ejecución

Inicia la aplicación Streamlit:

```bash
poetry run streamlit run app..py
```

La aplicación estará disponible en la dirección local que indique Streamlit, normalmente:

```text
http://localhost:8501
```

## Pruebas

Ejecuta todas las pruebas automatizadas:

```bash
poetry run python -m pytest -v
```

Para ejecutar las pruebas con información de cobertura:

```bash
poetry run python -m pytest --cov=. --cov-report=term-missing
```

## Tecnologías

- Python 3.12
- Streamlit
- HTTPX
- Poetry
- Pytest