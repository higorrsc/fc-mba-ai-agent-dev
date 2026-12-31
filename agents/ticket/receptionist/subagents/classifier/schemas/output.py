from pydantic import BaseModel, Field

from constants import TicketCategory


class TicketClassifierOutput(BaseModel):
    """Base model representing a ticket classifier output"""

    category: TicketCategory = Field(
        description="Categoria do ticket de suporte da Acme Cloud."
    )
    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Nível de confiança na classificação do ticket (0.0 a 1.0).",
    )
    justification: str = Field(
        description="Justificativa curta para a classificação do ticket, em português."
    )
    needs_refund: bool = Field(
        default=False,
        description=(
            "Indica se o ticket envolve um pedido de estorno/refund "
            "ou ajuste de valor na fatura."
        ),
    )
