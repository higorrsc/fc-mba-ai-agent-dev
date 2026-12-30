"""Session Manager for Agent"""

import asyncio

from dotenv import load_dotenv
from google.adk import Runner
from google.adk.apps import App
from google.adk.sessions import InMemorySessionService
from google.genai import types

from .agent import root_agent

load_dotenv()

session_service = InMemorySessionService()

app = App(
    root_agent=root_agent,
    name="operador_conta",
)

runner = Runner(
    app=app,
    session_service=session_service,
)


async def run_agent():

    sessao = await session_service.create_session(
        app_name="operador_conta",
        user_id="cliente_123",
    )

    conteudo = types.Content(
        role="user",
        parts=[types.Part.from_text(text="listar minhas faturas")],
    )

    async for event in runner.run_async(
        session_id=sessao.id,
        user_id=sessao.user_id,
        new_message=conteudo,
    ):
        # print(event)
        if event.is_final_response() and event.content and event.content.parts:
            print("Resposta final:", event.content.parts[0].text)


asyncio.run(run_agent())
