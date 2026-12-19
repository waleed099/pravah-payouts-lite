"""Partner API key checks. Keys are stored only as SHA-256 hashes."""
from __future__ import annotations

import hashlib
import hmac


def hash_key(raw_key: str) -> str:
    return hashlib.sha256(raw_key.encode("utf-8")).hexdigest()


def verify_api_key(presented: str, stored_hash: str) -> bool:
    """Constant-time comparison of a presented key against its stored hash.

    Empty or whitespace-only keys are rejected before hashing.
    """
    if not presented or not presented.strip():
        return False
    return hmac.compare_digest(hash_key(presented), stored_hash)
