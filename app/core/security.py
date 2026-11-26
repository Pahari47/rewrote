import hashlib
import secrets


def generate_api_key() -> tuple[str, str, str]:
    raw = "rw_" + secrets.token_urlsafe(32)
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    prefix = raw[:12]
    return raw, digest, prefix