from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import secrets
import time
from dataclasses import dataclass
from typing import Any

from fastapi import Cookie, HTTPException, Response


SESSION_COOKIE_NAME = "lego_admin_session"
PASSWORD_HASH_ALGORITHM = "pbkdf2_sha256"
DEFAULT_PASSWORD_ITERATIONS = 260_000
DEFAULT_SESSION_TTL_SECONDS = 8 * 60 * 60


@dataclass(frozen=True)
class AdminAuthSettings:
    email: str
    password_hash: str
    session_secret: str
    cookie_secure: bool
    session_ttl_seconds: int


@dataclass(frozen=True)
class AdminSession:
    email: str


def bool_from_env(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def get_admin_auth_settings() -> AdminAuthSettings:
    email = os.getenv("ADMIN_EMAIL", "").strip().lower()
    password_hash = os.getenv("ADMIN_PASSWORD_HASH", "").strip()
    session_secret = os.getenv("ADMIN_SESSION_SECRET", "").strip()

    missing = [
        name
        for name, value in {
            "ADMIN_EMAIL": email,
            "ADMIN_PASSWORD_HASH": password_hash,
            "ADMIN_SESSION_SECRET": session_secret,
        }.items()
        if not value
    ]
    if missing:
        raise RuntimeError(f"Missing admin auth environment variables: {', '.join(missing)}")

    return AdminAuthSettings(
        email=email,
        password_hash=password_hash,
        session_secret=session_secret,
        cookie_secure=bool_from_env(os.getenv("ADMIN_COOKIE_SECURE"), default=False),
        session_ttl_seconds=int(os.getenv("ADMIN_SESSION_TTL_SECONDS", str(DEFAULT_SESSION_TTL_SECONDS))),
    )


def base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")


def base64url_decode(value: str) -> bytes:
    padding = "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(value + padding)


def hash_password(password: str, iterations: int = DEFAULT_PASSWORD_ITERATIONS) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return "$".join(
        [
            PASSWORD_HASH_ALGORITHM,
            str(iterations),
            base64url_encode(salt),
            base64url_encode(digest),
        ]
    )


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        algorithm, iterations_text, salt_text, digest_text = stored_hash.split("$", 3)
        if algorithm != PASSWORD_HASH_ALGORITHM:
            return False
        iterations = int(iterations_text)
        salt = base64url_decode(salt_text)
        expected_digest = base64url_decode(digest_text)
    except (ValueError, TypeError):
        return False

    actual_digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return hmac.compare_digest(actual_digest, expected_digest)


def sign_payload(payload: str, secret: str) -> str:
    return hmac.new(secret.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).hexdigest()


def create_session_token(email: str, settings: AdminAuthSettings) -> str:
    payload = {
        "email": email,
        "exp": int(time.time()) + settings.session_ttl_seconds,
        "nonce": secrets.token_urlsafe(12),
    }
    encoded_payload = base64url_encode(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    signature = sign_payload(encoded_payload, settings.session_secret)
    return f"{encoded_payload}.{signature}"


def parse_session_token(token: str, settings: AdminAuthSettings) -> AdminSession | None:
    try:
        encoded_payload, signature = token.split(".", 1)
    except ValueError:
        return None

    expected_signature = sign_payload(encoded_payload, settings.session_secret)
    if not hmac.compare_digest(signature, expected_signature):
        return None

    try:
        payload: dict[str, Any] = json.loads(base64url_decode(encoded_payload))
    except (json.JSONDecodeError, ValueError):
        return None

    email = str(payload.get("email", "")).strip().lower()
    expires_at = int(payload.get("exp", 0))
    if email != settings.email or expires_at < int(time.time()):
        return None

    return AdminSession(email=email)


def set_session_cookie(response: Response, token: str, settings: AdminAuthSettings) -> None:
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=token,
        max_age=settings.session_ttl_seconds,
        httponly=True,
        secure=settings.cookie_secure,
        samesite="lax",
        path="/",
    )


def clear_session_cookie(response: Response, settings: AdminAuthSettings | None = None) -> None:
    secure = settings.cookie_secure if settings is not None else bool_from_env(os.getenv("ADMIN_COOKIE_SECURE"), default=False)
    response.delete_cookie(
        key=SESSION_COOKIE_NAME,
        path="/",
        secure=secure,
        httponly=True,
        samesite="lax",
    )


def require_admin_session(
    lego_admin_session: str | None = Cookie(default=None, alias=SESSION_COOKIE_NAME),
) -> AdminSession:
    if not lego_admin_session:
        raise HTTPException(status_code=401, detail="Admin authentication required.")

    settings = get_admin_auth_settings()
    session = parse_session_token(lego_admin_session, settings)
    if session is None:
        raise HTTPException(status_code=401, detail="Invalid or expired admin session.")
    return session


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Admin auth utilities.")
    parser.add_argument("--hash-password", help="Generate ADMIN_PASSWORD_HASH for this password.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.hash_password:
        print(hash_password(args.hash_password))
        return
    raise SystemExit("Use --hash-password <password>.")


if __name__ == "__main__":
    main()
