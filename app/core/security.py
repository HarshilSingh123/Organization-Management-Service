import os
import hashlib
import bcrypt
from jose import jwt
from datetime import datetime, timedelta

# JWT / config
JWT_SECRET = os.getenv('JWT_SECRET', 'replace_this_with_a_secure_random_secret')
JWT_ALGORITHM = os.getenv('JWT_ALGORITHM', 'HS256')
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', '60'))

# Helper: pre-hash password with SHA-256 to avoid bcrypt 72-byte limit and to normalize input
def _sha256_bytes(password: str) -> bytes:
    if isinstance(password, str):
        password = password.encode('utf-8')
    # produce hex digest bytes (64 hex chars) -> safe fixed length
    return hashlib.sha256(password).hexdigest().encode('utf-8')

def hash_password(password: str) -> str:
    """
    Pre-hash with SHA-256 then bcrypt-hash. Result returned as utf-8 string.
    """
    key = _sha256_bytes(password)
    hashed = bcrypt.hashpw(key, bcrypt.gensalt())
    return hashed.decode('utf-8')

def verify_password(plain: str, hashed: str) -> bool:
    """
    Verify a plain password against a stored bcrypt hash (which was created from SHA-256 of the plain).
    """
    try:
        key = _sha256_bytes(plain)
        return bcrypt.checkpw(key, hashed.encode('utf-8'))
    except Exception:
        return False

def create_access_token(subject: str, data: dict = None, expires_delta: int = None):
    to_encode = data.copy() if data else {}
    to_encode.update({"sub": subject})
    expire = datetime.utcnow() + timedelta(minutes=(expires_delta or ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return encoded_jwt

def decode_token(token: str):
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
