"""Account Operator Schema"""

from pydantic import BaseModel, Field


class AccountOperatorOutput(BaseModel):
    """Base model for account operator output"""

    status: str = Field(
        description=(
            "Status da ação: 'added', 'already_member', 'invalid_email', 'error'."
        )
    )
    message: str = Field(description="Mensagem de confirmação ou erro para o cliente.")
