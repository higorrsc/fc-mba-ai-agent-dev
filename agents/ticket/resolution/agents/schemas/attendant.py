"""Attendant Agent"""

from typing import Literal

from pydantic import BaseModel, Field


class AttendantOutput(BaseModel):
    """`Literal` em vez de `str`: o campo vira enum na function declaration e o
    modelo não consegue inventar um terceiro valor (ex.: "resolved"), que o
    `finish_ticket_node` leria como falha."""

    status: Literal["success", "error"] = Field(
        description=(
            "'success' quando você produziu uma resposta útil ao cliente — mesmo "
            "que a solução dependa de algo em andamento (incidente, prazo). "
            "'error' apenas quando NÃO foi possível responder."
        )
    )
    message: str = Field(description="Mensagem final para o cliente.")
