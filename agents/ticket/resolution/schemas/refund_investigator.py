"""Refund Investigator"""

from pydantic import BaseModel, Field

from constants import VerdictDecision


class RefundInvestigatorOutput(BaseModel):
    """Model representing a refund investigator output"""

    decision: VerdictDecision = Field(
        description=(
            "Veredito da política: 'refund' (estornar) "
            "ou 'escalate' (escalar a humano)."
        )
    )

    month: str = Field(description="Mês da fatura (ex.: YYYY-MM) quando for estornar.")

    item_ids: list[str] = Field(
        default_factory=list,
        description="Ids das linhas indevidas a estornar.",
    )

    reasoning: str = Field(
        description="Justificativa curta da decisão, para o handoff humano se escalar."
    )


class AutoRefundRequest(BaseModel):
    """Model representing a auto refund request"""

    refund_month: str = Field(description="Mês da fatura a estornar (YYYY-MM).")
    refund_amount: float = Field(description="Valor total a estornar.")
    refund_skus: str = Field(default="", description="SKUs das linhas a estornar.")
