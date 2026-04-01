from pydantic import BaseModel

class User(BaseModel):
    user_id: str
    waba_id: str
    phone_number: str
    phone_number_id: str
    name: str
    fech_reg: str
    fech_mod: str
    
    class Config:
        validate_assignment = True # Validar al asignar