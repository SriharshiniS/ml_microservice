import jwt
from fastapi import HTTPException

SECRET = "mysecretkey"

def verify_token(token: str):
    try:
        jwt.decode(token, SECRET, algorithms=["HS256"])
        return True
    except:
        raise HTTPException(status_code=401, detail="Invalid Token")