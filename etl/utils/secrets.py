# etl/utils/secrets.py
import os, hmac, hashlib

SECRET_ENV = "PERSON_HASH_SECRET"

def person_hash(person_id: str) -> str:
    secret = os.getenv(SECRET_ENV, "dev-secret")
    return hmac.new(secret.encode(), str(person_id).encode(), hashlib.sha256).hexdigest()