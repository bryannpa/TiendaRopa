
from fastapi import APIRouter, status, HTTPException

from models.vendedor import VendedorBase, VendedorID
from data.vendedor import (
    crear_vendedor,
    read_all_vendedores,
    actualizar_vendedor,
    eliminar_vendedor
)

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=VendedorID)
def registrar_vendedor(vendedor: VendedorBase):
    return crear_vendedor(vendedor)

@router.get("/",status_code=status.HTTP_200_OK, response_model=list[VendedorID])
def mostrar_vendedores():
    return read_all_vendedores()

@router.put("/{vendedor_id}", status_code=status.HTTP_202_ACCEPTED)
def modificar_vendedor(vendedor_id: int, vendedor: VendedorBase):
    actualizado = actualizar_vendedor(vendedor_id, vendedor)

    if not actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El vendedor no existe"
        )

    return {"mensaje": "Vendedor actualizado correctamente"}


@router.delete("/{vendedor_id}", status_code=status.HTTP_202_ACCEPTED)
def borrar_vendedor(vendedor_id: int):
    eliminado = eliminar_vendedor(vendedor_id)

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El vendedor no existe"
        )

    return {"mensaje": "Vendedor eliminado correctamente"}
