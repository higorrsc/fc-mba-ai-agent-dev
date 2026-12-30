"""Session Manager for Agent"""

from dotenv import load_dotenv
from fastapi import FastAPI
from google.adk import Runner
from google.adk.apps import App
from google.adk.sessions import DatabaseSessionService
from google.genai import types
from pydantic import BaseModel

from .agent import root_agent

load_dotenv()

# session_service = InMemorySessionService()
# session_service = SqliteSessionService(db_path="./operador_conta_session.db")
session_service = DatabaseSessionService(
    "postgresql+asyncpg://acme:acme@localhost:5433/acme"
)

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


app = FastAPI(title="Operador de Conta Acme")


@app.post("/sessao")
async def criar_sessao():
    """create an application session"""

    sessao = await session_service.create_session(
        app_name="operador_conta",
        user_id="cliente_123",
    )
    return {
        "session_id": sessao.id,
        "user_id": sessao.user_id,
    }


@app.post("/mensagem")
async def enviar_mensagem(request: MessageRequest):
    """Send message"""

    conteudo = types.Content(
        role="user",
        parts=[types.Part.from_text(text=request.mensagem)],
    )

    sessao = await session_service.get_session(
        app_name=runner.app_name,
        session_id=request.session_id,
        user_id="cliente_123",
    )

    if not sessao:
        return {"error": "Sessão não encontrada"}

    message = None
    async for event in runner.run_async(
        session_id=sessao.id,
        user_id=sessao.user_id,
        new_message=conteudo,
    ):
        # print(event)
        if event.is_final_response() and event.content and event.content.parts:
            message = event.content.parts[0].text

    return {"message": message}
