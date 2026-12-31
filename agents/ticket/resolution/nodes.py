"""Workflow Nodes"""

from google.adk import Context, Event
from google.adk.events import EventActions
from google.adk.workflow import node

from agents.ticket.resolution.schemas import (
    AttendantOutput,
    AutoRefundRequest,
    RefundInvestigatorOutput,
)
from config import get_settings
from constants import TicketCategory, TicketStatus
from database.repositories import get_ticket, update_ticket
from outside import get_invoice, issue_refund

settings = get_settings()

REFUND_MAX_LIMIT = settings.refund_max_limit
REFUND_APPROVAL_THRESHOLD = settings.refund_approval_threshold


async def _compute_refundable(
    customer_id: str,
    month: str,
    item_ids: list[str],
) -> dict:
    """
    SOMA o valor real das linhas `item_ids` da fatura `{month}` — SEM efeito colateral.

    Usado pelo `refund_gate` para decidir auto/aprovação/bloqueio ANTES de qualquer
    pausa. Não toca no billing nem no banco; só lê a fatura e soma. Retorna:
    - `{"status": "not_found", ...}`   — não há fatura no mês.
    - `{"status": "invalid", ...}`     — nenhum `item_id` casa com a fatura.
    - `{"status": "block_refund", "amount", "skus", ...}` — soma acima do teto absoluto.
    - `{"status": "ok", "amount", "skus"}` — pode estornar (gate decide auto vs HITL).
    """

    inv = await get_invoice(customer_id, month)
    if "error" in inv:
        return {"status": "not_found", "reason": inv["error"]}

    by_id = {it["id"]: it for it in inv["items"]}
    selected = [by_id[i] for i in item_ids if i in by_id]
    if not selected:
        return {
            "status": "invalid",
            "reason": f"Nenhuma linha válida em {month} para os ids {item_ids}.",
        }

    amount = sum(it["amount"] for it in selected)
    skus = ", ".join(it["sku"] for it in selected)
    if amount > REFUND_MAX_LIMIT:
        return {
            "status": "block_refund",
            "amount": amount,
            "skus": skus,
            "reason": (
                f"Refund de S${amount} acima do teto absoluto S${REFUND_MAX_LIMIT:.0f}."
            ),
        }

    return {
        "status": "ok",
        "amount": amount,
        "skus": skus,
    }


def _needs_refund_resolution(needs_refund: bool, confidence: float) -> bool:
    """Helper to check if needs refund"""

    return needs_refund and confidence >= 0.6


@node()
async def triage_ticket_node(ctx: Context) -> Event:
    """Node for ticket triage"""

    ticket_id = ctx.state.get("ticket_id")
    ticket = await get_ticket(ticket_id)
    if not ticket:
        return Event(message=f"Ticket {ticket_id} não encontrado")

    classification = ticket.classification
    if classification.category == TicketCategory.OUT_OF_SCOPE:
        return Event(actions=EventActions(route="refuse"))

    ctx.state["ticket_message"] = ticket.message
    ctx.state["classification_justification"] = classification.justification
    ctx.state["customer_id"] = ticket.customer_id

    if _needs_refund_resolution(classification.needs_refund, classification.confidence):
        return Event(actions=EventActions(route="refund_investigator"))

    return Event(actions=EventActions(route="attendant"))


@node
async def refuse_ticket_node(ticket_id: str) -> None:
    """Node called when refuse a ticket"""

    ticket = await get_ticket(ticket_id)
    if not ticket:
        return Event(message=f"Ticket {ticket_id} não encontrado")

    message = (
        "Olá! Este canal é exclusivo para suporte da Acme Cloud (faturamento, "
        "bugs, recursos e configuração da plataforma). Não identificamos um pedido "
        "de suporte na sua mensagem. Se precisar de ajuda com a plataforma, "
        "descreva o problema e abriremos um novo atendimento"
    )
    ticket.response = message
    ticket.status = TicketStatus.RESOLVED

    await update_ticket(ticket)

    return Event(message=message)


@node
async def finish_ticket_node(ticket_id: str, node_input: AttendantOutput) -> Event:
    """Last node at ticket workflow"""

    ticket = await get_ticket(ticket_id)
    if not ticket:
        return Event(message=f"Ticket {ticket_id} não encontrado")

    message = node_input.message
    ticket.response = message
    ticket.status = (
        TicketStatus.RESOLVED if node_input.status == "success" else TicketStatus.FAILED
    )

    await update_ticket(ticket)

    return Event(message=message)


@node
async def triage_refund_node(
    ctx: Context,
    node_input: RefundInvestigatorOutput,
) -> Event:
    """Check if need refund"""

    if node_input.decision != "refund":
        pass

    month = node_input.month or ""
    item_ids = node_input.item_ids or []
    customer_id = ctx.state.get("customer_id")
    calc = await _compute_refundable(customer_id, month, item_ids)

    if calc["status"] in ("not_found", "invalid", "block_refund"):
        pass

    if calc["amount"] > REFUND_APPROVAL_THRESHOLD:
        pass

    auto_refund_request = AutoRefundRequest(
        refund_month=month,
        refund_amount=calc["amount"],
        refund_skus=calc["skus"],
    )

    return Event(actions=EventActions(route="auto_refund"), output=auto_refund_request)


async def auto_refund_node(ctx: Context, node_input: AutoRefundRequest) -> Event:
    """Auto refund node"""

    ticket_id = ctx.state.get("ticket_id")
    ticket = await get_ticket(ticket_id)
    if not ticket:
        return Event(message=f"Ticket {ticket_id} não encontrado")

    await issue_refund(
        customer_id=ticket.customer_id,
        amount=node_input.refund_amount,
        reason=f"Refund aprovado pelo agente de suporte (ticket {ticket_id})",
    )

    ticket.response = (
        f"Olá! Seu pedido de reembolso foi aprovado e processado. "
        f"O valor de S${node_input.refund_amount:.2f} referente à fatura "
        f"de {node_input.refund_month} (linhas: {node_input.refund_skus}) "
        f"será creditado em sua conta em até 5 dias úteis."
    )

    ticket.status = TicketStatus.RESOLVED
    await update_ticket(ticket)

    return Event(message=ticket.response)
