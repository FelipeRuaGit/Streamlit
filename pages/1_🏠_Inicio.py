# streamlit_fastapi_homepage.py
# Página de inicio interactiva dedicada a FastAPI — creada con Streamlit
# Ejecútala con: streamlit run streamlit_fastapi_homepage.py

import streamlit as st
import textwrap
import json
from typing import Any, Dict

st.set_page_config(page_title="FastAPI — Guía Interactiva", layout="wide")

# ----------------------- Helper utilities -----------------------

def render_code_block(code: str, language: str = "python"):
    st.code(code, language=language)


def pretty_json(obj: Any):
    st.json(obj)


# ----------------------- Sidebar -----------------------
with st.sidebar:
    st.title("FastAPI — Inicio")
    st.markdown("Una guía / página de inicio interactiva sobre FastAPI usando Python y Streamlit.")
    section = st.radio("Sección", [
        "Resumen",
        "Instalación & Quickstart",
        "Ejemplos (Endpoints)",
        "Pydantic & Schemas",
        "Dependencias & Seguridad",
        "WebSockets / Background Tasks",
        "Bases de datos (SQLAlchemy)",
        "Testing & Deployment",
        "Buenísimas prácticas",
        "Recursos y Links"
    ])

# ----------------------- Header -----------------------
st.title("FastAPI — Página de Inicio Interactiva")
st.write("Bienvenido: esta página está pensada como una referencia práctica, con ejemplos listos para copiar y usar.")

# ----------------------- Sections -----------------------
if section == "Resumen":
    st.header("¿Qué es FastAPI?")
    st.markdown(
        "FastAPI es un framework moderno, rápido (alto rendimiento) para construir APIs con Python 3.8+ basado en tipos de Python. "
        "Usa Starlette para la parte ASGI y Pydantic para validación y serialización de datos."
    )
    st.subheader("Por qué elegir FastAPI")
    st.markdown("- Rendimiento cercano a frameworks asíncronos como Node / Go.\n- Validación automática con Pydantic.\n- Documentación automática (OpenAPI / Swagger).\n- Excelente para microservicios y prototipos rápidos.")
    st.subheader("Conceptos clave")
    st.markdown("- Endpoints (rutas)\n- Pydantic models (schemas)\n- Dependencias\n- Background tasks\n- WebSockets\n- ASGI, async/await")

elif section == "Instalación & Quickstart":
    st.header("Instalación rápida")
    st.markdown("Recomendado crear un virtualenv o usar pipx/poetry. Ejemplos con pip:")
    render_code_block("""
python -m venv .venv
source .venv/bin/activate  # (mac/linux)
.\.venv\\Scripts\\activate  # (windows)
pip install --upgrade pip
pip install fastapi uvicorn[standard]
""", "bash")

    st.subheader("Primer 'Hello World' con FastAPI")
    hello_code = textwrap.dedent(
        """
from fastapi import FastAPI

app = FastAPI()

@app.get('/')
async def read_root():
    return {"message": "Hello, FastAPI!"}

# Ejecuta: uvicorn module_name:app --reload
"""
    )
    render_code_block(hello_code)
    st.markdown("Explicación: `uvicorn` es el servidor ASGI recomendado. Usa `--reload` para desarrollo.")

    st.subheader("Ver documentación automática")
    st.markdown("- Swagger UI: `http://127.0.0.1:8000/docs`\n- Redoc: `http://127.0.0.1:8000/redoc`")

elif section == "Ejemplos (Endpoints)":
    st.header("Ejemplos de endpoints — sin y con async")
    st.markdown("Ejemplo con parámetros, path params, query params y respuestas:")
    endpoints_code = textwrap.dedent(
        """
from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()

@app.get('/items/{item_id}')
def read_item(item_id: int, q: Optional[str] = None):
    if item_id == 0:
        raise HTTPException(status_code=404, detail='Item not found')
    return {"item_id": item_id, "q": q}

@app.post('/items/')
async def create_item(item: dict):
    return {"created": item}
"""
    )
    render_code_block(endpoints_code)

    st.subheader("Simulador rápido de petición (mock)")
    with st.form("request_sim"):
        method = st.selectbox("Método", ["GET", "POST", "PUT", "DELETE"])
        path = st.text_input("Path (ej: /items/1)", "/items/1")
        body_text = st.text_area("JSON body (opcional)", "{}")
        submitted = st.form_submit_button("Simular petición")
    if submitted:
        st.markdown("**Resultado simulado** — esta app no envía la petición, solo muestra cómo podrías procesarla en FastAPI")
        try:
            parsed = json.loads(body_text)
        except Exception as e:
            st.error(f"Body JSON inválido: {e}")
            parsed = None
        st.write({
            "method": method,
            "path": path,
            "body_parsed": parsed,
            "note": "Aquí mostrarías validación con Pydantic y respuestas HTTP reales"
        })

elif section == "Pydantic & Schemas":
    st.header("Pydantic: validación y modelos (schemas)")
    st.markdown("Pydantic permite definir modelos con tipado que FastAPI usa para validar y documentar.")
    pyd_code = textwrap.dedent(
        """
from pydantic import BaseModel
from typing import Optional

class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

@app.post('/items/')
async def create_item(item: Item):
    return {"item": item}
"""
    )
    render_code_block(pyd_code)

    st.subheader("Generador interactivo de JSON para Item")
    with st.form("item_form"):
        name = st.text_input("name", "Guitarra")
        description = st.text_input("description", "Acústica")
        price = st.number_input("price", min_value=0.0, value=199.99)
        tax = st.number_input("tax (opcional)", min_value=0.0, value=0.0)
        sent = st.form_submit_button("Generar JSON")
    if sent:
        item_obj = {"name": name, "description": description, "price": price, "tax": tax or None}
        st.markdown("JSON generado (válido para enviar a un endpoint POST /items/):")
        pretty_json(item_obj)

elif section == "Dependencias & Seguridad":
    st.header("Dependencias (Dependency Injection) & Seguridad básica")
    st.markdown("FastAPI facilita la inyección de dependencias con la función `Depends`. Ideal para autenticar, validar, y compartir lógica.")
    dep_code = textwrap.dedent(
        """
from fastapi import Depends, HTTPException, status

async def fake_auth(token: str = Depends()):
    if token != 'secreto':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return True

@app.get('/protected')
async def protected_route(auth: bool = Depends(fake_auth)):
    return {"hello": "protected"}
"""
    )
    render_code_block(dep_code)

    st.subheader("Autenticación recomendada")
    st.markdown("- OAuth2 + JWT (con `fastapi.security`).\n- Para proyectos serios, usar proveedores como Auth0, Firebase Auth o Identity Provider de tu elección.")

elif section == "WebSockets / Background Tasks":
    st.header("WebSockets y Background Tasks")
    st.markdown("FastAPI soporta WebSockets nativamente y permite tareas en background con `BackgroundTasks`.")
    ws_code = textwrap.dedent(
        """
from fastapi import WebSocket

@app.websocket('/ws')
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"recibido: {data}")
"""
    )
    render_code_block(ws_code)
    bg_code = textwrap.dedent(
        """
from fastapi import BackgroundTasks

def write_log(message: str):
    with open('log.txt', 'a') as f:
        f.write(message + "\n")

@app.post('/send')
async def send_message(message: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(write_log, message)
    return {"status": "queued"}
"""
    )
    render_code_block(bg_code)

elif section == "Bases de datos (SQLAlchemy)":
    st.header("Usar bases de datos — ejemplo con SQLAlchemy + Alembic")
    st.markdown("Este bloque muestra una estructura típica: `database.py`, `models.py`, `crud.py` y uso en endpoints.")
    db_code = textwrap.dedent(
        """
# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# models.py
from sqlalchemy import Column, Integer, String
from .database import Base

class Item(Base):
    __tablename__ = 'items'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)

# dependency usage in endpoints
from fastapi import Depends
from sqlalchemy.orm import Session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
"""
    )
    render_code_block(db_code)
    st.markdown("Para migraciones, se recomienda Alembic. En proyectos asíncronos se puede usar `encode/databases` o `SQLModel` si prefieres integración Pydantic+SQL.")

elif section == "Testing & Deployment":
    st.header("Testing (pytest) & Deployment")
    st.markdown("Ejemplo básico de test usando TestClient")
    test_code = textwrap.dedent(
        """
from fastapi.testclient import TestClient

client = TestClient(app)

def test_read_root():
    response = client.get('/')
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, FastAPI!"}
"""
    )
    render_code_block(test_code)

    st.subheader("Despliegue")
    st.markdown("- Uvicorn/Gunicorn en servidores Linux (systemd)\n- Contenedores Docker (recomendado)\n- Plataformas: AWS ECS/Fargate, Google Cloud Run, Azure App Service, Railway, Render.")
    docker_example = textwrap.dedent(
        """
# Dockerfile simple
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    )
    render_code_block(docker_example)

elif section == "Buenísimas prácticas":
    st.header("Buenas prácticas y rendimiento")
    st.markdown("- Validar y tipar tus modelos con Pydantic.\n- Evita operaciones CPU-bound en endpoints asíncronos — usa workers.\n- Usa `uvicorn --workers` o Gunicorn+Uvicorn para procesos múltiples.\n- Añade métricas (Prometheus) y tracing (OpenTelemetry).\n- Maneja errores con excepciones claras y logging centralizado.")
    st.subheader("Seguridad")
    st.markdown("- No expongas secretos en código; usa variables de entorno.\n- Configura CORS apropiadamente.\n- Limita tamaños de payloads y protege endpoints sensibles.\n- Revisa dependencias con `pip-audit` o `safety`.")

elif section == "Recursos y Links":
    st.header("Recursos recomendados")
    st.markdown(
        "- Documentación oficial: https://fastapi.tiangolo.com\n- Tutoriales de Pydantic y SQLAlchemy\n- Ejemplos en GitHub: busca `tiangolo/fastapi`\n- Herramientas: Uvicorn, Gunicorn, Alembic, SQLModel"
    )
    st.subheader("Plantillas & Cursos")
    st.markdown("Busca plantillas y starters en GitHub para estructurar tu proyecto: `app/routers`, `app/models`, `app/schemas`, `app/crud`.")

# ----------------------- Footer / Extras -----------------------
st.markdown("---")
col1, col2 = st.columns([3, 1])
with col1:
    st.write("¿Quieres que añada ejemplos concretos (OAuth2 + JWT, CRUD completo con SQLAlchemy, o una demo con WebSockets)?")
with col2:
    if st.button("Solicitar ejemplo específico"):
        st.info("Dime cuál ejemplo quieres y lo agrego directamente al archivo o lo muestro en la página.")

st.caption("Generado: Página interactiva para aprender y crear APIs con FastAPI — creada con Streamlit.")
