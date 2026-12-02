
from fastapi import APIRouter, status, HTTPException
from pydantic import BaseModel

from models.usuario import UsuarioID, UsuarioBase, UsuarioRegistro

from data.usuario import (
    crearar_usuario,
    crear_usuario_con_contrasena,
    read_all_usuarios,
    actualizar_usuario,
    eliminar_usuario,
    desactivar_usuario,
    mostrar_usuarios_inactivos,
    buscar_usuario_por_correo,
    verificar_contrasena
)

router = APIRouter()


class DatosLogin(BaseModel):
    correo: str
    contrasena: str



@router.post("/registro", status_code=status.HTTP_201_CREATED)
def registrar_comprador(usuario: UsuarioRegistro):

    existente = buscar_usuario_por_correo(usuario.correo)

    if existente:
        raise HTTPException(
            status_code=400,
            detail="Este correo ya está registrado"
        )

    if len(usuario.contrasena) < 6:
        raise HTTPException(
            status_code=400,
            detail="La contraseña debe tener mínimo 6 caracteres"
        )

    nuevo_usuario = crear_usuario_con_contrasena(usuario)

    return {
        "mensaje": "Comprador registrado correctamente",
        "id": nuevo_usuario.id,
        "nombre": nuevo_usuario.nombre,
        "tipo": "comprador"
    }



@router.post("/login")
def login_comprador(datos: DatosLogin):

    usuario = buscar_usuario_por_correo(datos.correo)

    if usuario is None:
        raise HTTPException(
            status_code=401,
            detail="Correo o contraseña incorrectos"
        )

    if not verificar_contrasena(
        datos.contrasena,
        usuario.get("contrasena", "")
    ):
        raise HTTPException(
            status_code=401,
            detail="Correo o contraseña incorrectos"
        )

    if usuario["activo"].lower() != "true":
        raise HTTPException(
            status_code=403,
            detail="Esta cuenta está desactivada"
        )

    return {
        "mensaje": "Inicio de sesión correcto",
        "id": int(usuario["id"]),
        "nombre": usuario["nombre"],
        "tipo": "comprador"
    }



@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UsuarioID)
def mostrar_usuario(usuario: UsuarioBase):
    return crearar_usuario(usuario)



@router.get("/", status_code=status.HTTP_200_OK, response_model=list[UsuarioID])
def mostrar_usuarios():
    return read_all_usuarios()



@router.put("/{usuario_id}")
def modificar_usuario(usuario_id: int, usuario: UsuarioBase):

    actualizado = actualizar_usuario(usuario_id, usuario)

    if not actualizado:
        raise HTTPException(
            status_code=404,
            detail="El usuario no existe"
        )

    return {"mensaje": "Usuario actualizado correctamente"}



@router.delete("/{usuario_id}")
def borrar_usuario(usuario_id: int):

    eliminado = eliminar_usuario(usuario_id)

    if not eliminado:
        raise HTTPException(
            status_code=404,
            detail="El usuario no existe"
        )

    return {"mensaje": "Usuario eliminado correctamente"}



@router.put("/desactivar/{usuario_id}")
def desactivar(usuario_id: int):

    resultado = desactivar_usuario(usuario_id)

    if not resultado:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return {"mensaje": "Usuario desactivado correctamente"}



@router.get("/inactivos")
def listar_usuarios_inactivos():
    return mostrar_usuarios_inactivos()
