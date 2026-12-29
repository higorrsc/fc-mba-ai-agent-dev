"""Account Operator Agent"""

from google.adk import Agent
from google.adk.tools.tool_context import ToolContext

FATURAS: list[dict[str, str | float]] = [
    {
        "id": "fatura_001",
        "cliente_id": "cliente_123",
        "valor": 49.99,
        "data_emissao": "2026-10-01",
        "data_vencimento": "2026-11-01",
        "status": "paga",
    },
    {
        "id": "fatura_002",
        "cliente_id": "cliente_123",
        "valor": 49.99,
        "data_emissao": "2026-11-01",
        "data_vencimento": "2026-12-01",
        "status": "pendente",
    },
]

ASSINATURAS: dict[str, dict] = {
    "cliente_123": {
        "plano": "Pro",
        "status": "ativa",
        "renovacao": "2027-01-01",
    }
}


def listar_faturas(cliente_id: str) -> dict:
    """Listar as faturas de um cliente específico

    Args:
        cliente_id (str): O ID único do cliente

    Returns:
        dict: Faturas encontradas para o cliente
    """
    return {
        "faturas": [fatura for fatura in FATURAS if fatura["cliente_id"] == cliente_id]
    }


def cancelar_assinatura(cliente_id: str, senha: str, tool_context: ToolContext) -> dict:
    """Cancelar assinatura de um cliente específico

    Args:
        cliente_id (str): ID único do cliente
        senha (str): Senha fornecida pelo cliente para autenticação

    Returns:
        dict: Dicionário contendo o status da operação de cancelamento
    """
    if tool_context.tool_confirmation is None:
        tool_context.request_confirmation(
            hint="O valor da assinatura é alto. Tem certeza que deseja cancelar?",
            payload={
                "cliente_id": cliente_id,
                "senha": "",
            },
        )

        return {"status": "aguardando_confirmacao"}

    if not tool_context.tool_confirmation.confirmed:
        return {
            "status": "nao_cancelada",
            "mensagem": "Cancelamento não confirmado pelo usuário",
        }

    if senha != "senha_secreta":
        return {
            "status": "nao_cancelada",
            "mensagem": "Senha incorreta",
        }

    assinatura = ASSINATURAS.get(cliente_id)
    if assinatura is not None:
        assinatura["status"] = "cancelada"

    return {
        "status": "cancelada",
        "cliente_id": cliente_id,
    }


consultor_faturas_subagent = Agent(
    name="consultor_faturas",
    description=(
        "Especialista em faturas, responsável por listar "
        "as faturas de um cliente específico"
    ),
    instruction="""
        Você é um consultor de faturas da Acme.
        Você é responsável por:
            - Listar as faturas de um cliente específico.
        O usuário precisa fornecer o ID do cliente para que você possa
        buscar as informações corretas.
        Seja cordial e direto.
    """,
    model="gemini-3.5-flash-lite",
    tools=[
        listar_faturas,
    ],
    disallow_transfer_to_peers=True,
    # disallow_transfer_to_parent=True,
)

consultor_assinaturas_subagent = Agent(
    name="consultor_assinaturas",
    description=(
        "Especialista em assinaturas, responsável por informar "
        "ao cliente sobre sua assinatura"
    ),
    instruction="""
        Você é um consultor de assinaturas da Acme.
        Você é responsável por:
            - Informar ao cliente sobre sua assinatura: plano, status e renovação.
        O usuário precisa fornecer o ID do cliente para que você possa
        buscar as informações corretas.
        Seja cordial e direto.
    """,
    model="gemini-3.5-flash-lite",
    tools=[
        cancelar_assinatura,
    ],
    disallow_transfer_to_peers=True,
)

# coordenador
root_agent = Agent(
    name="operador_conta",
    description=(
        "Coordenador responsável por ajudar o cliente a "
        "gerenciar a conta, incluindo faturas e assinatura."
    ),
    instruction="""
        Você é o atendente de conta interativo da Acme.
        Seja cordial e direto.
    """,
    model="gemini-3.5-flash-lite",
    # tools=[
    #     listar_faturas,
    #     cancelar_assinatura,
    # ],
    sub_agents=[
        consultor_faturas_subagent,
        consultor_assinaturas_subagent,
    ],
)
