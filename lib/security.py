import bcrypt
from lib.logger import logger

def hash_password(plain_password: str) -> str:
    """Hash a plain password and return the bcrypt hash as str."""
    if isinstance(plain_password, str):
        plain_password = plain_password.encode('utf-8')
    hashed = bcrypt.hashpw(plain_password, bcrypt.gensalt())
    return hashed.decode('utf-8')

def check_password(stored_password: str, provided_password: str) -> bool:
    """Check provided_password against stored_password.

    If stored_password appears to be a bcrypt hash (starts with $2b$ or $2a$), use bcrypt.
    Otherwise fall back to plain-text comparison for backward compatibility.
    """
    try:
        if not stored_password:
            return False
        if isinstance(stored_password, bytes):
            stored = stored_password
        else:
            stored = stored_password.encode('utf-8')

        # Detect bcrypt hash prefix
        if stored.startswith(b'$2'):
            # use bcrypt
            return bcrypt.checkpw(provided_password.encode('utf-8'), stored)
        else:
            # fallback to plaintext compare (legacy)
            ok = stored.decode('utf-8') == provided_password
            if ok:
                logger.warning('User authenticated with plaintext password; consider migrating to bcrypt.')
            return ok
    except Exception as e:
        logger.exception(f'Error verificando contraseña: {e}')
        return False
