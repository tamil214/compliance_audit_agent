"""Retrieval-augmented generation over the Compliance Audit corpus.

Chunking, embedding, vector storage (Chroma), and the retrieve-augment-
generate loop behind ``POST /ask``.
"""

from compliance_audit.rag.chunking import Chunk, chunk_corpus, chunk_document
from compliance_audit.rag.pipeline import AskResult, RAGPipeline
from compliance_audit.rag.store import SearchResult, VectorStore

__all__ = [
    "AskResult",
    "Chunk",
    "RAGPipeline",
    "SearchResult",
    "VectorStore",
    "chunk_corpus",
    "chunk_document",
]
