import hashlib
from typing import Any, Dict

from pydantic import BaseModel, Field


def generate_document_id(
    source: str,
    content: str,
    scope_key: str = ""
) -> str:
    """Generate a deterministic document ID."""

    clean_filename = source.replace("\\", "/").split("/")[-1]

    raw_key = f"{clean_filename}:{scope_key}:{content.strip()}"

    content_hash = hashlib.sha256(
        raw_key.encode("utf-8")
    ).hexdigest()[:12]

    sanitized_prefix = "".join(
        c if c.isalnum() else "_"
        for c in clean_filename
    )

    return f"{sanitized_prefix}_{content_hash}"


class DocumentRecord(BaseModel):
    document_id: str
    content: str
    source: str
    metadata: Dict[str, Any] = Field(default_factory=dict)