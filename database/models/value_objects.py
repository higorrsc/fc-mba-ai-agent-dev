"""Value objects"""

from dataclasses import dataclass

from constants import TicketCategory


@dataclass()
class ClassificationModel:
    """Value object embutido (composite) — espelha o ClassificationSchema.

    NÃO é tabela/relacionamento: estes campos viram colunas `cls_*` na própria
    linha de `tickets` e são acessados como um único objeto `classification`.
    """

    category: TicketCategory
    confidence: float
    justification: str
    needs_refund: bool
