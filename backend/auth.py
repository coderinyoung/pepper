import os
from typing import Annotated
from fastapi import Depends, HTTPException 
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer 
import jwt
from jwt import PyJWKClient 

SUPABASE_URL = os.getenv('SUPABASE_URL')

jwt_client = PyJWKClient(SUPABASE_URL + "/auth/v1/.well-known/jwks.json")
security = HTTPBearer()

def get_current_user_id( 
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)]
):
    token = credentials.credentials

    try :
        signing_key = jwt_client.get_signing_key_from_jwt(token)
        ans = jwt.decode(
            token,
            signing_key,
            audience="authenticated",
            algorithms=["ES256"],)
    except jwt.PyJWTError:
        raise HTTPException (401, 'Invalid or expired token')

    return ans['sub']

