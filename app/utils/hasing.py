import bcrypt

MAX_BCRYPT_BYTES = 72

def hash_password(password: str) -> str:
    # bcrypt works with bytes
    password_bytes = password.encode("utf-8")[:MAX_BCRYPT_BYTES]
    hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
    return hashed.decode("utf-8")

def verify_password(password: str, hashed_password: str) -> bool:
    password_bytes = password.encode("utf-8")[:MAX_BCRYPT_BYTES]
    return bcrypt.checkpw(password_bytes, hashed_password.encode("utf-8"))
