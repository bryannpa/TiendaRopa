
import os
import uuid

from fastapi import (
    APIRouter, status, HTTPException,
    UploadFile, File, Form, Header
)

from models.prenda import PrendaBase, PrendaRespuesta

from data.prenda import (
    crear_prenda,
    read_prenda,
    actualizar_prenda,
    eliminar_prenda,
    buscar_prenda_por_id,
    buscar_prenda_por_nombre
)

from data.vendedor import read_all_vendedores

router = APIRouter()

CARPETA_IMAGENES = "imagenes"
os.makedirs(CARPETA_IMAGENES, exist_ok=True)



def verificar_vendedor(vendedor_sesion: int):

    vendedores = read_all_vendedores()

    for vendedor in vendedores:
        if vendedor.id == vendedor_sesion:
            return vendedor

    raise HTTPException(
        status_code=403,
        detail="Debes iniciar sesión como vendedor para realizar esta acción"
    )



async def guardar_imagen(imagen: UploadFile):

    if imagen.content_type not in [
        "image/jpeg",
        "image/png",
        "image/webp"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Selecciona una imagen JPG, PNG o WEBP"
        )

    extension = os.path.splitext(imagen.filename)[1].lower()

    nombre_archivo = str(uuid.uuid4()) + extension
    ruta = os.path.join(CARPETA_IMAGENES, nombre_archivo)

    contenido = await imagen.read()

    if len(contenido) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="La imagen no puede superar los 5 MB"
        )

    with open(ruta, "wb") as archivo:
        archivo.write(contenido)

    return "/imagenes/" + nombre_archivo



@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=PrendaRespuesta
)
async def registrar_prenda(
    tipo: str = Form(...),
    talla: str = Form(...),
    precio: float = Form(...),
    cantidad: int = Form(...),
    color: str = Form(...),
    vendedor_id: int = Form(...),
    imagen: UploadFile = File(...),
    vendedor_sesion: int = Header(..., alias="X-Vendedor-Id")
):

    verificar_vendedor(vendedor_sesion)

    if vendedor_id != vendedor_sesion:
        raise HTTPException(
            status_code=403,
            detail="Solo puedes registrar prendas con tu cuenta de vendedor"
        )

    vendedores = read_all_vendedores()
    vendedor_encontrado = None

    for vendedor in vendedores:
        if vendedor.id == vendedor_id:
            vendedor_encontrado = vendedor
            break

    if vendedor_encontrado is None:
        raise HTTPException(
            status_code=404,
            detail="El vendedor no existe"
        )

    imagen_url = await guardar_imagen(imagen)

    nueva_prenda = PrendaBase(
        tipo=tipo,
        talla=talla,
        precio=precio,
        cantidad=cantidad,
        color=color,
        vendedor_id=vendedor_id,
        imagen=imagen_url
    )

    prenda_creada = crear_prenda(nueva_prenda)

    return PrendaRespuesta(
        **prenda_creada.model_dump(),
        nombre_vendedor=vendedor_encontrado.nombre
    )



@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[PrendaRespuesta]
)
def mostrar_prenda():

    prendas = read_prenda()
    vendedores = read_all_vendedores()

    resultados = []

    for prenda in prendas:

        nombre_vendedor = "desconocido"

        for vendedor in vendedores:
            if vendedor.id == prenda.vendedor_id:
                nombre_vendedor = vendedor.nombre
                break

        prenda_respuesta = PrendaRespuesta(
            **prenda.model_dump(),
            nombre_vendedor=nombre_vendedor
        )

        resultados.append(prenda_respuesta)

    return resultados



@router.get("/buscar/{nombre}")
def buscar_por_nombre(nombre: str):

    prendas = buscar_prenda_por_nombre(nombre)

    if not prendas:
        raise HTTPException(
            status_code=404,
            detail="No se encontraron prendas con ese nombre"
        )

    return prendas



@router.get("/{prenda_id}")
def buscar_prenda(prenda_id: int):

    prenda = buscar_prenda_por_id(prenda_id)

    if prenda is None:
        raise HTTPException(
            status_code=404,
            detail="La prenda no existe"
        )

    return prenda



@router.put("/{prenda_id}")
async def modificar_prenda(
    prenda_id: int,
    tipo: str = Form(...),
    talla: str = Form(...),
    precio: float = Form(...),
    cantidad: int = Form(...),
    color: str = Form(...),
    vendedor_id: int = Form(...),
    imagen: UploadFile = File(None),
    vendedor_sesion: int = Header(..., alias="X-Vendedor-Id")
):

    verificar_vendedor(vendedor_sesion)

    prenda_existente = buscar_prenda_por_id(prenda_id)

    if prenda_existente is None:
        raise HTTPException(
            status_code=404,
            detail="La prenda no existe"
        )

    if prenda_existente.vendedor_id != vendedor_sesion:
        raise HTTPException(
            status_code=403,
            detail="No puedes modificar prendas de otro vendedor"
        )

    if vendedor_id != vendedor_sesion:
        raise HTTPException(
            status_code=403,
            detail="No puedes asignar la prenda a otro vendedor"
        )

    imagen_url = prenda_existente.imagen

    if imagen is not None and imagen.filename:
        imagen_url = await guardar_imagen(imagen)

    prenda_actualizada = PrendaBase(
        tipo=tipo,
        talla=talla,
        precio=precio,
        cantidad=cantidad,
        color=color,
        vendedor_id=vendedor_id,
        imagen=imagen_url
    )

    actualizada = actualizar_prenda(
        prenda_id,
        prenda_actualizada
    )

    if not actualizada:
        raise HTTPException(
            status_code=404,
            detail="La prenda no existe"
        )

    return {"mensaje": "Prenda actualizada correctamente"}


@router.delete("/{prenda_id}")
def borrar_prenda(
    prenda_id: int,
    vendedor_sesion: int = Header(..., alias="X-Vendedor-Id")
):

    verificar_vendedor(vendedor_sesion)

    prenda_existente = buscar_prenda_por_id(prenda_id)

    if prenda_existente is None:
        raise HTTPException(
            status_code=404,
            detail="La prenda no existe"
        )


    if prenda_existente.vendedor_id != vendedor_sesion:
        raise HTTPException(
            status_code=403,
            detail="No puedes eliminar prendas de otro vendedor"
        )

    eliminada = eliminar_prenda(prenda_id)

    if not eliminada:
        raise HTTPException(
            status_code=404,
            detail="La prenda no existe"
        )

    return {"mensaje": "Prenda eliminada correctamente"}
