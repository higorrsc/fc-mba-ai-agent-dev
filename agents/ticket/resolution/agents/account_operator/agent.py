"""Account Operator Agent"""

from google.adk import Agent

from agents.ticket.resolution.agents.schemas import AccountOperatorOutput
from config import get_settings
from mcp_clients import create_account_toolset

settings = get_settings()


# state
_INSTRUCTION = """Você é o Operador de Conta da Acme Cloud. Você EXECUTA ações de
conta (adicionar membro à equipe, etc).

Mensagem do Ticket: {ticket_message}
Cliente ID: {customer_id}

# Retorno
{
    "status": <status>,
    "message": <message>
}

# Restrições:

Você SÓ pode declarar added/already_member/invalid_email
após receber a resposta correspondente da tool MCP.
Se a tool não estiver disponível na sua lista de ferramentas,
ou se a chamada falhar,
retorne status: 'error' informando que a ação não pôde ser executada e
que o ticket será encaminhado.
"""


account_operator_agent = Agent(
    name="account_operator",
    description=("Especialista em ações de conta (adicionar membro à equipe, etc)."),
    # mode="single_turn",
    model=settings.llm_model,
    instruction=_INSTRUCTION,
    tools=[create_account_toolset()],  # mcp
    output_schema=AccountOperatorOutput,
)
