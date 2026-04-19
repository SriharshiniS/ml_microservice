from fastapi import Header, HTTPException

VALID_KEYS = ["12345", "67890"]

def verify_api_key(api_key: str = Header(None)):
    if api_key not in VALID_KEYS:
        raise HTTPException(status_code=403, detail="Invalid API Key")