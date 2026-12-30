"""Session Manager for Agent"""

import os

from dotenv import load_dotenv
from fastapi import FastAPI
from google.adk import Runner
from google.adk.apps import App
from google.adk.sessions.sqlite_session_service import SqliteSessionService
from google.genai import types
from pydantic import BaseModel

from .agent import root_agent

load_dotenv()

CURRENT_PATH = __file__.rsplit("/", 1)[0]
# criar a pasta .adk se não existir
if not os.path.exists(f"{CURRENT_PATH}/.adk"):
    os.makedirs(f"{CURRENT_PATH}/.adk")
session_service = SqliteSessionService(f"{CURRENT_PATH}/.adk/session.db")


adk_app = App(
    root_agent=root_agent,
    name="operador_conta",
)

runner = Runner(
    app=adk_app,
    session_service=session_service,
)


class MessageRequest(BaseModel):
    """Message request body"""

    mensagem: str
    session_id: str


class NovaSessaoRequest(BaseModel):
    """New session for a user"""

    user_id: str


app = FastAPI(title="Operador de Conta Acme")


def get_user(user_id: str = "user_1") -> dict:
    """Return user information"""

    users = [
        {
            "user_id": "user_1",
            "cliente_id": "cliente_123",
        },
        {
            "user_id": "user_2",
            "cliente_id": "cliente_456",
        },
    ]
    for user in users:
        if user["user_id"] == user_id:
            return user

    return {
        "user_id": user_id,
        "cliente_id": "cliente_123",
    }


@app.post("/sessao")
async def criar_sessao(request: NovaSessaoRequest | None = None):
    """Create an application session"""

    user_id = request.user_id if request and request.user_id else "user_1"
    user = get_user(user_id=user_id)
    sessao = await session_service.create_session(
        app_name=runner.app_name,
        user_id=user["user_id"],
        state={"cliente_id": user["cliente_id"]},
    )
    return {"session_id": sessao.id}


@app.post("/mensagem")
async def enviar_mensagem(request: MessageRequest):
    """Send message"""

    user = get_user()

    conteudo = types.Content(
        role="user",
        parts=[types.Part.from_text(text=request.mensagem)],
    )

    sessao = await session_service.get_session(
        session_id=request.session_id,
        user_id=user["user_id"],
        app_name=runner.app_name,
    )

    if not sessao:
        return {"error": "Sessão não encontrada."}

    message = None
    async for event in runner.run_async(
        session_id=sessao.id,
        user_id=sessao.user_id,
        new_message=conteudo,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            print(event.actions.state_delta.get("operador_conta_resultado"))
            message = event.content.parts[0].text

    return {"message": message}


@app.get("/")
async def teste_direto():
    """Route to direct test with default message"""

    user = get_user()
    sessao = await session_service.create_session(
        app_name=runner.app_name,
        user_id=user["user_id"],
    )

    conteudo = types.Content(
        role="user",
        parts=[types.Part.from_text(text="listar minhas faturas")],
    )

    message = None
    async for event in runner.run_async(
        session_id=sessao.id,
        user_id=sessao.user_id,
        new_message=conteudo,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            message = event.content.parts[0].text

    return {"message": message}
