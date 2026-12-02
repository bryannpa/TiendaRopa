from pydantic import BaseModel


class PrendaBase(BaseModel):
    tipo: str
    talla: str
    precio: float
    cantidad: int
    color: str
    vendedor_id: int
    imagen: str = ""


class PrendaID(PrendaBase):
    id: int


class PrendaRespuesta(PrendaID):
    nombre_vendedor: str
