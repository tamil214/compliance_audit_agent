"""Domain report for the Compliance Audit brief (CB-05)."""

import re
from typing import Any

from compliance_audit.models import Corpus

_POLICY_RE = re.compile(
    r"\b(policy|access|retention|audit|control|compliance|evidence|finding)\b", re.I
)
_UNCERTAIN_RE = re.compile(r"\b(uncertain|cannot|missing|unknown|unable|not confirmed)\b", re.I)
_RISK_RE = re.compile(r"\b(risk|high|critical|violation|gap|exception)\b", re.I)


def _matches(text: str, pattern: re.Pattern[str]) -> list[str]:
    return sorted({m.group(0).lower() for m in pattern.finditer(text)})


def build_report(corpus: Corpus) -> dict[str, Any]:
    """Build an evidence-linked findings report with uncertainty flags."""
    policy_docs = [
        {"id": d.id, "title": d.title}
        for d in corpus.documents
        if _POLICY_RE.search(d.title + " " + d.content[:400])
    ]

    findings = []
    uncertainties = []
    for ticket in corpus.tickets:
        text = f"{ticket.title} {ticket.description}"
        finding = {
            "id": ticket.id,
            "title": ticket.title,
            "priority": ticket.priority.value,
            "status": ticket.status.value,
            "policy_signals": _matches(text, _POLICY_RE),
            "risk_signals": _matches(text, _RISK_RE),
            "evidence_documents": [d["id"] for d in policy_docs],
        }
        findings.append(finding)
        if _UNCERTAIN_RE.search(text):
            uncertainties.append(
                {"id": ticket.id, "title": ticket.title, "reason": "uncertain or missing evidence"}
            )

    return {
        "product": "Compliance Audit",
        "document_count": len(corpus.documents),
        "ticket_count": len(corpus.tickets),
        "policy_documents": policy_docs,
        "findings": findings,
        "uncertainty_flags": uncertainties,
        "risk_summary": {
            "high_or_critical": sum(
                1 for t in corpus.tickets if t.priority.value in {"high", "urgent"}
            ),
            "open": sum(1 for t in corpus.tickets if t.status.value == "open"),
        },
        "report_sections": [
            "Policy scope",
            "Evidence-linked findings",
            "Uncertainty flags",
            "Risk ratings",
            "Recommended remediation",
        ],
    }
