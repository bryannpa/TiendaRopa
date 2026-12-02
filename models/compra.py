
from pydantic import BaseModel
from datetime import datetime


class CompraBase(BaseModel):
    usuario_id: int
    prenda_id: int
    vendedor_id: int
    cantidad: int
    precio_unitario: float
    fecha: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class CompraID(CompraBase):
    id: int


class CompraRespuesta(BaseModel):
    id: int
    usuario_id: int
    usuario: str
    prenda_id: int
    prenda: str
    vendedor_id: int
    vendedor: str
    cantidad: int
    precio_unitario: float
    fecha: str
    total: float
