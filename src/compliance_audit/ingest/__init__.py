"""Ingestion pipeline: load heterogeneous sources into one clean corpus."""

from compliance_audit.ingest.pipeline import IngestReport, run_pipeline
from compliance_audit.ingest.quality import QualityIssue, check_corpus
from compliance_audit.ingest.settings import Settings
from compliance_audit.models import Corpus

__all__ = [
    "Corpus",
    "IngestReport",
    "QualityIssue",
    "Settings",
    "check_corpus",
    "run_pipeline",
]
