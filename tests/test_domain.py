"""Tests for the CB-05 compliance domain report."""

from compliance_audit.domain import build_report
from compliance_audit.models import Corpus, Document, Ticket, TicketPriority


def test_build_report_creates_findings_report() -> None:
    corpus = Corpus(
        documents=[
            Document(
                id="P1",
                title="Access Control Policy",
                source_uri="file:///policy.md",
                content="MFA required.",
            ),
        ],
        tickets=[
            Ticket(
                id="F1",
                title="Missing MFA",
                requester="auditor@x.com",
                priority=TicketPriority.HIGH,
                description="access control gap",
            ),
            Ticket(
                id="F2",
                title="Uncertain evidence",
                requester="audit@x.com",
                description="cannot confirm control",
            ),
        ],
    )
    report = build_report(corpus)
    assert report["product"] == "Compliance Audit"
    assert report["policy_documents"]
    assert len(report["findings"]) == 2
    assert report["uncertainty_flags"]
    assert report["risk_summary"]["high_or_critical"] == 1
