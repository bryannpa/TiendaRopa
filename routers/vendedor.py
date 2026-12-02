
from fastapi import APIRouter, status, HTTPException
from pydantic import BaseModel

from models.vendedor import VendedorBase, VendedorID, VendedorRegistro

from data.vendedor import (
    crear_vendedor,
    crear_vendedor_con_contrasena,
    read_all_vendedores,
    actualizar_vendedor,
    eliminar_vendedor,
    buscar_vendedor_por_correo,
    verificar_contrasena
)

router = APIRouter()


class DatosLogin(BaseModel):
    correo: str
    contrasena: str



@router.post("/registro", status_code=status.HTTP_201_CREATED)
def registrar_vendedor_con_cuenta(vendedor: VendedorRegistro):

    existente = buscar_vendedor_por_correo(vendedor.correo)

    if existente:
        raise HTTPException(
            status_code=400,
            detail="Este correo ya está registrado"
        )

    if len(vendedor.contrasena) < 6:
        raise HTTPException(
            status_code=400,
            detail="La contraseña debe tener mínimo 6 caracteres"
        )

    nuevo_vendedor = crear_vendedor_con_contrasena(vendedor)

    return {
        "mensaje": "Vendedor registrado correctamente",
        "id": nuevo_vendedor.id,
        "nombre": nuevo_vendedor.nombre,
        "tipo": "vendedor"
    }



@router.post("/login")
def login_vendedor(datos: DatosLogin):

    vendedor = buscar_vendedor_por_correo(datos.correo)

    if vendedor is None:
        raise HTTPException(
            status_code=401,
            detail="Correo o contraseña incorrectos"
        )

    if not verificar_contrasena(
        datos.contrasena,
        vendedor.get("contrasena", "")
    ):
        raise HTTPException(
            status_code=401,
            detail="Correo o contraseña incorrectos"
        )

    return {
        "mensaje": "Inicio de sesión correcto",
        "id": int(vendedor["id"]),
        "nombre": vendedor["nombre"],
        "tipo": "vendedor"
    }



@router.post("/", status_code=status.HTTP_201_CREATED, response_model=VendedorID)
def registrar_vendedor(vendedor: VendedorBase):
    return crear_vendedor(vendedor)



@router.get("/", status_code=status.HTTP_200_OK, response_model=list[VendedorID])
def mostrar_vendedores():
    return read_all_vendedores()



@router.put("/{vendedor_id}")
def modificar_vendedor(vendedor_id: int, vendedor: VendedorBase):

    actualizado = actualizar_vendedor(vendedor_id, vendedor)

    if not actualizado:
        raise HTTPException(
            status_code=404,
            detail="El vendedor no existe"
        )

    return {"mensaje": "Vendedor actualizado correctamente"}



@router.delete("/{vendedor_id}")
def borrar_vendedor(vendedor_id: int):

    eliminado = eliminar_vendedor(vendedor_id)

    if not eliminado:
        raise HTTPException(
            status_code=404,
            detail="El vendedor no existe"
        )

    return {"mensaje": "Vendedor eliminado correctamente"}
