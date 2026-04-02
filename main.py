import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

# SQLite is stored outside the synced project folder to avoid local file-lock issues.
DB_DIR = Path.home() / "AppData" / "Local" / "calculadora_api"
DB_PATH = DB_DIR / "calculadora.db"
FRONTEND_PATH = Path(__file__).with_name("front.html")

app = FastAPI(title="Calculadora API",
                  description="API de Calculadora para Sistemas Distribuidos",
                  version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class OperationInput(BaseModel):
    a: float
    b: float


class ResultadoResponse(BaseModel):
    operacao: str
    a: float
    b: float
    resultado: float


class HistoricoResponse(ResultadoResponse):
    id: int


def init_db() -> None:
    DB_DIR.mkdir(parents=True, exist_ok=True)
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS historico (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                operacao TEXT NOT NULL,
                a REAL NOT NULL,
                b REAL NOT NULL,
                resultado REAL NOT NULL
            )
            """
        )
        conn.commit()


def salvar_operacao(operacao: str, a: float, b: float, resultado: float) -> None:
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO historico (operacao, a, b, resultado)
            VALUES (?, ?, ?, ?)
            """,
            (operacao, a, b, resultado),
        )
        conn.commit()


@app.on_event("startup")
def startup() -> None:
    init_db()


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    return conn


@app.get("/", response_class=FileResponse)
def read_root() -> FileResponse:
    return FileResponse(FRONTEND_PATH)


@app.get("/api")
def api_info() -> dict[str, str]:
    return {"message": "Calculadora API online"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/historico", response_model=list[HistoricoResponse])
def historico() -> list[HistoricoResponse]:
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, operacao, a, b, resultado FROM historico ORDER BY id DESC"
        ).fetchall()

    return [HistoricoResponse(**dict(row)) for row in rows]


@app.post("/soma")
def soma(data: OperationInput) -> ResultadoResponse:
    resultado = data.a + data.b
    salvar_operacao("soma", data.a, data.b, resultado)
    return ResultadoResponse(operacao="soma", a=data.a, b=data.b, resultado=resultado)


@app.post("/subtracao")
def subtracao(data: OperationInput) -> ResultadoResponse:
    resultado = data.a - data.b
    salvar_operacao("subtracao", data.a, data.b, resultado)
    return ResultadoResponse(operacao="subtracao", a=data.a, b=data.b, resultado=resultado)


@app.post("/multiplicacao")
def multiplicacao(data: OperationInput) -> ResultadoResponse:
    resultado = data.a * data.b
    salvar_operacao("multiplicacao", data.a, data.b, resultado)
    return ResultadoResponse(operacao="multiplicacao", a=data.a, b=data.b, resultado=resultado)


@app.post("/divisao")
def divisao(data: OperationInput) -> ResultadoResponse:
    if data.b == 0:
        raise HTTPException(status_code=400, detail="Divisao por zero nao e permitida")

    resultado = data.a / data.b
    salvar_operacao("divisao", data.a, data.b, resultado)
    return ResultadoResponse(operacao="divisao", a=data.a, b=data.b, resultado=resultado)
