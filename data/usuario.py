
import csv

from models.usuario import UsuarioBase, UsuarioID

import os

data_base = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "usuario.csv"
)

column_fields = [
    "id",
    "nombre",
    "apellido",
    "correo",
    "telefono",
    "activo"
]


def preparar_csv():
    filas = []

    if os.path.exists(data_base):
        with open(data_base, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.reader(archivo)
            filas = list(reader)


    if filas and filas[0] == column_fields:
        return


    datos = filas


    if filas and "id" in filas[0]:
        datos = filas[1:]

    with open(data_base, "w", newline="", encoding="utf-8") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(column_fields)

        for fila in datos:
            if len(fila) == 5:
                fila.append("True")

            if len(fila) == 6:
                writer.writerow(fila)

    print("CSV preparado correctamente")


def auto_id():
    try:
        with open(data_base, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.DictReader(archivo)

            ids = []

            for row in reader:
                if "id" in row and row["id"].isdigit():
                    ids.append(int(row["id"]))

            if len(ids) > 0:
                return max(ids) + 1

            return 1

    except FileNotFoundError:
        return 1


def write_usuario_into_csv(registrar):
    archivo_nuevo = (
        not os.path.exists(data_base)
        or os.path.getsize(data_base) == 0
    )

    with open(data_base, "a", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(
            archivo,
            fieldnames=column_fields
        )

        if archivo_nuevo:
            writer.writeheader()

        writer.writerow(registrar.model_dump())


def guardar_usuarios(usuarios):
    with open(data_base, "w", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(
            archivo,
            fieldnames=column_fields
        )

        writer.writeheader()

        for usuario in usuarios:
            writer.writerow(usuario.model_dump())


def crearar_usuario(usuario: UsuarioBase):
    new_id = auto_id()

    new_usuario_ID = UsuarioID(
        id=new_id,
        **usuario.model_dump()
    )

    write_usuario_into_csv(new_usuario_ID)

    return new_usuario_ID


def read_all_usuarios():
    usuarios = []

    print("RUTA DEL ARCHIVO:", data_base)
    print("¿EXISTE EL ARCHIVO?:", os.path.exists(data_base))

    with open(data_base, "r", newline="", encoding="utf-8") as archivo:
        reader = csv.DictReader(archivo)

        print("ENCABEZADOS:", reader.fieldnames)

        for row in reader:
            print("REGISTRO ENCONTRADO:", row)

            usuario = UsuarioID(
                id=int(row["id"]),
                nombre=row["nombre"],
                apellido=row["apellido"],
                correo=row["correo"],
                telefono=row["telefono"],
                activo=row["activo"].lower() == "true"
            )

            usuarios.append(usuario)

    print("TOTAL DE USUARIOS:", len(usuarios))
    return usuarios


def actualizar_usuario(usuario_id: int, usuario_actualizado: UsuarioBase):
    usuarios = read_all_usuarios()

    for i in range(len(usuarios)):
        if usuarios[i].id == usuario_id:

            usuarios[i] = UsuarioID(
                id=usuario_id,
                **usuario_actualizado.model_dump()
            )

            guardar_usuarios(usuarios)
            return True

    return False


def eliminar_usuario(usuario_id: int):
    usuarios = read_all_usuarios()
    usuarios_actualizados = []

    for usuario in usuarios:
        if usuario.id != usuario_id:
            usuarios_actualizados.append(usuario)

    if len(usuarios) == len(usuarios_actualizados):
        return False

    guardar_usuarios(usuarios_actualizados)
    return True


def desactivar_usuario(usuario_id: int):
    usuarios = read_all_usuarios()

    for usuario in usuarios:
        if usuario.id == usuario_id:
            usuario.activo = False
            guardar_usuarios(usuarios)
            return True

    return False


def mostrar_usuarios_inactivos():
    usuarios = read_all_usuarios()
    inactivos = []

    for usuario in usuarios:
        if usuario.activo == False:
            inactivos.append(usuario)

    return inactivos

def probar_csv():
    with open(data_base, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()

    print("CONTENIDO COMPLETO DEL CSV:")
    print(contenido)

    return contenido

preparar_csv()