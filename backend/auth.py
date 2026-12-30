import os
from typing import Annotated
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer 

SUPABASE_URL = os.getenv('SUPABASE_URL')

security = HTTPBearer()

def get_current_user_id( 
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)]
):
    return "test-user"

