import os
from decouple import config

SECRET_KEY = config("SECRET_KEY", default="")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY não definida. Configure a variável de ambiente SECRET_KEY.")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 120

_allowed = os.getenv("CORS_ALLOWED_ORIGINS", "http://localhost:5173")
CORS_SETTINGS = {
    "allow_origins": [o.strip() for o in _allowed.split(",") if o.strip()],
    "allow_credentials": True,
    "allow_methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    "allow_headers": ["Authorization", "Content-Type"],
}
