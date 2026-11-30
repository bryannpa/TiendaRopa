
from fastapi import APIRouter, status, HTTPException
from data.usuario import desactivar_usuario
from data.usuario import mostrar_usuarios_inactivos
from models.usuario import UsuarioID, UsuarioBase
from data.usuario import (
    crearar_usuario,
    read_all_usuarios,
    actualizar_usuario,
    eliminar_usuario
)

router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UsuarioID)
def mostrar_usuario(usuario: UsuarioBase):
    return crearar_usuario(usuario)

@router.get("/", status_code=status.HTTP_200_OK, response_model=list[UsuarioID])
def mostrar_usuarios():
    return read_all_usuarios()

@router.put("/{usuario_id}", status_code=status.HTTP_202_ACCEPTED)
def modificar_usuario(usuario_id: int, usuario: UsuarioBase):
    actualizado = actualizar_usuario(usuario_id, usuario)

    if not actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe"
        )

    return {"mensaje": "Usuario actualizado correctamente"}


@router.delete("/{usuario_id}", status_code=status.HTTP_202_ACCEPTED)
def borrar_usuario(usuario_id: int):
    eliminado = eliminar_usuario(usuario_id)

    if not eliminado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe"
        )

    return {"mensaje": "Usuario eliminado correctamente"}

@router.put("/desactivar/{usuario_id}")
def desactivar(usuario_id: int):
    resultado = desactivar_usuario(usuario_id)

    if resultado == False:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return {"mensaje": "Usuario desactivado correctamente"}

@router.get("/inactivos")
def listar_usuarios_inactivos():
    return mostrar_usuarios_inactivos()

@router.get("/probar")
def probar():
    from data.usuario import probar_csv
    return probar_csv()