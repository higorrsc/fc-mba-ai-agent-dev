"""Second AI Agent"""

from google.adk import Agent

root_agent = Agent(
    name="meu_agente2",
    instruction="""
        Escreva um código Python que imprima 'Olá, Mundo!' usando a função print().
        Certifique-se de que o código seja simples e fácil de entender.
    """,
    model="gemini-3-flash-preview",
)
