"""Custom error hierarchy for Compliance Audit.

The hierarchy lets callers distinguish recoverable problems (bad input,
invalid state transitions) from fatal/internal ones:

- ``ValidationError`` / ``InvalidStateTransitionError`` are recoverable —
  the caller can fix the input or retry with a different state.
- ``ComplianceInternalError`` signals an unexpected failure that should not be
  swallowed.
"""


class ComplianceError(Exception):
    """Base class for all Compliance Audit errors."""


class ValidationError(ComplianceError, ValueError):
    """Recoverable: input failed domain validation."""


class NotFoundError(ComplianceError):
    """Recoverable: a referenced entity does not exist."""


class InvalidStateTransitionError(ComplianceError):
    """Recoverable: an operation is not allowed in the current state."""


class ComplianceInternalError(ComplianceError):
    """Fatal: an unexpected internal failure."""


class LLMError(ComplianceError):
    """Base class for LLM call failures."""


class LLMProviderError(LLMError):
    """The model provider call failed or returned an unusable response."""


class LLMTimeoutError(LLMError):
    """The model provider call exceeded the configured timeout."""


class LLMInvalidOutputError(LLMError):
    """The model output failed schema validation after all retries."""


class LLMCostCapExceededError(LLMError):
    """A model call exceeded the configured per-call cost cap."""
