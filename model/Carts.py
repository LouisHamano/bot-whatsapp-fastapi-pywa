from pydantic import BaseModel
from typing import Optional

class Carts(BaseModel):
    id: int | None
    phone_number: str | None
    marca: str | None
    num_fab: str | None
    nombre: str | None
    precio: float | None
    text_llegada: str | None
    vendedor: str | None
    fech_reg: str | None
    fech_mod: str | None
    
    class Config:
        validate_assignment = True # Validar al asignar