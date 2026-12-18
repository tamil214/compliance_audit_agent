"""Prompt construction for Compliance Audit LLM calls.

Prompts now live in the versioned ``compliance_audit.prompts`` library; this
module keeps the historical import path working.
"""

from compliance_audit.models import Ticket
from compliance_audit.prompts.ticket_summary import ticket_summary_prompt as _render


def ticket_summary_prompt(ticket: Ticket) -> str:
    """Build the prompt used to summarize a support ticket."""
    return _render(ticket)
