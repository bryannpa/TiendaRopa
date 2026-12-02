
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from datetime import datetime

from models.compra import CompraBase, CompraRespuesta
from models.prenda import PrendaBase

from data.compra import (
    crear_compra,
    read_all_compras,
    actualizar_compra,
    eliminar_compra
)

from data.prenda import (
    read_prenda,
    actualizar_prenda
)

from data.usuario import read_all_usuarios
from data.vendedor import read_all_vendedores


router = APIRouter()


class CompraSolicitud(BaseModel):
    usuario_id: int
    prenda_id: int
    cantidad: int


def buscar_por_id(elementos, elemento_id):
    for elemento in elementos:
        if elemento.id == elemento_id:
            return elemento
    return None


def guardar_cantidad_prenda(prenda, cantidad):
    datos = PrendaBase(
        tipo=prenda.tipo,
        talla=prenda.talla,
        precio=prenda.precio,
        cantidad=cantidad,
        color=prenda.color,
        vendedor_id=prenda.vendedor_id,
        imagen=prenda.imagen
    )

    return actualizar_prenda(prenda.id, datos)


def validar_comprador(usuario_id):
    usuario = buscar_por_id(
        read_all_usuarios(),
        usuario_id
    )

    if usuario is None:
        raise HTTPException(
            status_code=404,
            detail="El comprador no existe"
        )

    if not usuario.activo:
        raise HTTPException(
            status_code=400,
            detail="La cuenta del comprador está inactiva"
        )

    return usuario


def construir_respuesta(compra, usuarios, prendas, vendedores):
    usuario = buscar_por_id(usuarios, compra.usuario_id)
    prenda = buscar_por_id(prendas, compra.prenda_id)
    vendedor = buscar_por_id(vendedores, compra.vendedor_id)

    nombre_usuario = (
        f"{usuario.nombre} {usuario.apellido}"
        if usuario else "Desconocido"
    )

    nombre_prenda = (
        f"{prenda.tipo} {prenda.color}, talla {prenda.talla}"
        if prenda else "Prenda eliminada"
    )

    nombre_vendedor = (
        f"{vendedor.nombre} {vendedor.apellido}"
        if vendedor else "Desconocido"
    )

    return CompraRespuesta(
        id=compra.id,
        usuario_id=compra.usuario_id,
        usuario=nombre_usuario,
        prenda_id=compra.prenda_id,
        prenda=nombre_prenda,
        vendedor_id=compra.vendedor_id,
        vendedor=nombre_vendedor,
        cantidad=compra.cantidad,
        precio_unitario=compra.precio_unitario,
        fecha=compra.fecha,
        total=compra.precio_unitario * compra.cantidad
    )


# REGISTRAR COMPRA
@router.post("/", status_code=status.HTTP_201_CREATED)
def registrar_compra(compra: CompraSolicitud):

    validar_comprador(compra.usuario_id)

    if compra.cantidad <= 0:
        raise HTTPException(
            status_code=400,
            detail="La cantidad debe ser mayor que cero"
        )

    prenda = buscar_por_id(
        read_prenda(),
        compra.prenda_id
    )

    if prenda is None:
        raise HTTPException(
            status_code=404,
            detail="La prenda no existe"
        )

    if prenda.cantidad < compra.cantidad:
        raise HTTPException(
            status_code=400,
            detail="No hay suficientes unidades disponibles"
        )

    cantidad_original = prenda.cantidad

    if not guardar_cantidad_prenda(
        prenda,
        cantidad_original - compra.cantidad
    ):
        raise HTTPException(
            status_code=500,
            detail="No se pudo actualizar el inventario"
        )

    nueva_compra = CompraBase(
        usuario_id=compra.usuario_id,
        prenda_id=prenda.id,
        vendedor_id=prenda.vendedor_id,
        cantidad=compra.cantidad,
        precio_unitario=prenda.precio,
        fecha=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    try:
        compra_guardada = crear_compra(nueva_compra)

    except Exception:
        guardar_cantidad_prenda(prenda, cantidad_original)

        raise HTTPException(
            status_code=500,
            detail="No se pudo guardar la compra; se restauró el inventario"
        )

    return {
        "mensaje": "¡Compra realizada correctamente!",
        "compra": compra_guardada,
        "total": compra_guardada.precio_unitario * compra_guardada.cantidad
    }


# MOSTRAR TODAS LAS COMPRAS
@router.get("/", response_model=list[CompraRespuesta])
def mostrar_compras():

    compras = read_all_compras()
    usuarios = read_all_usuarios()
    prendas = read_prenda()
    vendedores = read_all_vendedores()

    return [
        construir_respuesta(compra, usuarios, prendas, vendedores)
        for compra in compras
    ]


# MOSTRAR COMPRAS DE UN COMPRADOR
@router.get("/usuario/{usuario_id}", response_model=list[CompraRespuesta])
def compras_de_usuario(usuario_id: int):

    compras = read_all_compras()
    usuarios = read_all_usuarios()
    prendas = read_prenda()
    vendedores = read_all_vendedores()

    compras_usuario = [
        compra
        for compra in compras
        if compra.usuario_id == usuario_id
    ]

    return [
        construir_respuesta(compra, usuarios, prendas, vendedores)
        for compra in compras_usuario
    ]


# ACTUALIZAR COMPRA
@router.put("/{compra_id}")
def modificar_compra(compra_id: int, datos: CompraSolicitud):

    compra_anterior = buscar_por_id(
        read_all_compras(),
        compra_id
    )

    if compra_anterior is None:
        raise HTTPException(
            status_code=404,
            detail="La compra no existe"
        )

    validar_comprador(datos.usuario_id)

    if datos.cantidad <= 0:
        raise HTTPException(
            status_code=400,
            detail="La cantidad debe ser mayor que cero"
        )

    prendas = read_prenda()

    prenda_anterior = buscar_por_id(
        prendas,
        compra_anterior.prenda_id
    )

    prenda_nueva = buscar_por_id(
        prendas,
        datos.prenda_id
    )

    if prenda_nueva is None:
        raise HTTPException(
            status_code=404,
            detail="La nueva prenda no existe"
        )

    if prenda_anterior is None:
        raise HTTPException(
            status_code=400,
            detail="No se puede modificar: la prenda anterior ya no existe"
        )

    disponibles_nueva = prenda_nueva.cantidad

    if prenda_nueva.id == prenda_anterior.id:
        disponibles_nueva += compra_anterior.cantidad

    if disponibles_nueva < datos.cantidad:
        raise HTTPException(
            status_code=400,
            detail="No hay suficientes unidades disponibles"
        )

    cambios = {}

    if prenda_anterior.id == prenda_nueva.id:
        cambios[prenda_nueva.id] = (
            prenda_nueva,
            disponibles_nueva - datos.cantidad
        )

    else:
        cambios[prenda_anterior.id] = (
            prenda_anterior,
            prenda_anterior.cantidad + compra_anterior.cantidad
        )

        cambios[prenda_nueva.id] = (
            prenda_nueva,
            prenda_nueva.cantidad - datos.cantidad
        )

    guardados = []

    for prenda, nueva_cantidad in cambios.values():

        cantidad_original = prenda.cantidad

        if not guardar_cantidad_prenda(prenda, nueva_cantidad):

            for prenda_guardada, cantidad_original in reversed(guardados):
                guardar_cantidad_prenda(
                    prenda_guardada,
                    cantidad_original
                )

            raise HTTPException(
                status_code=500,
                detail="No se pudo actualizar el inventario"
            )

        guardados.append((prenda, cantidad_original))

    compra_actualizada = CompraBase(
        usuario_id=datos.usuario_id,
        prenda_id=prenda_nueva.id,
        vendedor_id=prenda_nueva.vendedor_id,
        cantidad=datos.cantidad,
        precio_unitario=prenda_nueva.precio,
        fecha=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    if not actualizar_compra(compra_id, compra_actualizada):

        for prenda, cantidad_original in reversed(guardados):
            guardar_cantidad_prenda(prenda, cantidad_original)

        raise HTTPException(
            status_code=500,
            detail="No se pudo actualizar la compra; se restauró el inventario"
        )

    return {
        "mensaje": "Compra e inventario actualizados correctamente"
    }


# ELIMINAR COMPRA
@router.delete("/{compra_id}")
def borrar_compra(compra_id: int):

    compra = buscar_por_id(
        read_all_compras(),
        compra_id
    )

    if compra is None:
        raise HTTPException(
            status_code=404,
            detail="La compra no existe"
        )

    prenda = buscar_por_id(
        read_prenda(),
        compra.prenda_id
    )

    if prenda is None:
        raise HTTPException(
            status_code=400,
            detail="No se puede devolver el inventario porque la prenda ya no existe"
        )

    cantidad_anterior = prenda.cantidad

    if not guardar_cantidad_prenda(
        prenda,
        cantidad_anterior + compra.cantidad
    ):
        raise HTTPException(
            status_code=500,
            detail="No se pudo devolver la cantidad al inventario"
        )

    if not eliminar_compra(compra_id):

        guardar_cantidad_prenda(prenda, cantidad_anterior)

        raise HTTPException(
            status_code=500,
            detail="No se pudo eliminar la compra; se restauró el inventario"
        )

    return {
        "mensaje": "Compra eliminada y unidades devueltas al inventario"
    }
