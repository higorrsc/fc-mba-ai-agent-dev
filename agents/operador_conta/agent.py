"""Account Operator Agent"""

from google.adk import Agent

FATURAS = [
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


root_agent = Agent(
    name="operador_conta",
    instruction="""
        Você é o atendente de conta interativo da Acme.
        Você é responsável por:
            - Informar ao cliente sobre sua assinatura: o plano, status e renovação.
            - Tirar dúvidas sobre as faturas do cliente.
            - Cancelar a assinatura do cliente, se solicitado.
        O usuário precisa fornecer o ID do cliente para que você possa buscar as
        informações corretas.
        Seja cordial e direto.
    """,
    model="gemini-3-flash-preview",
    tools=[listar_faturas],
)
