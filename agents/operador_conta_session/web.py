"""Session Manager for Agent"""

from dotenv import load_dotenv
from fastapi import FastAPI
from google.adk import Runner
from google.adk.apps import App
from google.adk.sessions import InMemorySessionService
from google.genai import types

from .agent import root_agent

load_dotenv()

session_service = InMemorySessionService()

adk_app = App(
    root_agent=root_agent,
    name="operador_conta",
)

runner = Runner(
    app=adk_app,
    session_service=session_service,
)

app = FastAPI(title="Operador de Conta Acme")


@app.get("/")
async def teste_direto():

    sessao = await session_service.create_session(
        app_name="operador_conta",
        user_id="cliente_123",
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
        # print(event)
        if event.is_final_response() and event.content and event.content.parts:
            message = event.content.parts[0].text

    return {"message": message}
