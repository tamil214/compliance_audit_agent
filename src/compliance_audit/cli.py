"""Command-line interface for Compliance Audit."""

import argparse

from compliance_audit import __version__


def main() -> None:
    """Entry point for the ``compliance`` command."""
    parser = argparse.ArgumentParser(
        prog="compliance",
        description="Compliance Audit - Policy evidence and audit-trail copilot.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"compliance-audit {__version__}",
    )
    parser.parse_args()
