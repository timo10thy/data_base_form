from pydantic import BaseModel



class PromoteUserRequest(BaseModel):
    confirm: bool
