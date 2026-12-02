
import csv
import os
import hashlib
import secrets

from models.usuario import UsuarioBase, UsuarioID, UsuarioRegistro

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
    "activo",
    "contrasena"
]



def proteger_contrasena(contrasena):
    salt = secrets.token_hex(16)

    clave = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode(),
        salt.encode(),
        100000
    )

    return salt + "$" + clave.hex()



def verificar_contrasena(contrasena, contrasena_guardada):
    if not contrasena_guardada or "$" not in contrasena_guardada:
        return False

    salt, clave_guardada = contrasena_guardada.split("$")

    clave = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode(),
        salt.encode(),
        100000
    )

    return secrets.compare_digest(clave.hex(), clave_guardada)



def preparar_csv():
    filas = []

    if os.path.exists(data_base):
        with open(data_base, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.reader(archivo)
            filas = list(reader)

    datos = filas

    if filas and filas[0][0] == "id":
        datos = filas[1:]

    with open(data_base, "w", newline="", encoding="utf-8") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(column_fields)

        for fila in datos:
            if len(fila) == 6:
                fila.append("")

            if len(fila) == 7:
                writer.writerow(fila)



def auto_id():
    usuarios = read_all_usuarios()

    if not usuarios:
        return 1

    return max(usuario.id for usuario in usuarios) + 1



def write_usuario_into_csv(registrar, contrasena_guardada=""):
    archivo_nuevo = (
        not os.path.exists(data_base)
        or os.path.getsize(data_base) == 0
    )

    with open(data_base, "a", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=column_fields)

        if archivo_nuevo:
            writer.writeheader()

        datos = registrar.model_dump()
        datos["contrasena"] = contrasena_guardada

        writer.writerow(datos)



def crearar_usuario(usuario: UsuarioBase):
    nuevo_usuario = UsuarioID(
        id=auto_id(),
        **usuario.model_dump()
    )

    write_usuario_into_csv(nuevo_usuario)

    return nuevo_usuario



def crear_usuario_con_contrasena(usuario: UsuarioRegistro):
    datos = usuario.model_dump(exclude={"contrasena"})

    nuevo_usuario = UsuarioID(
        id=auto_id(),
        **datos
    )

    clave = proteger_contrasena(usuario.contrasena)

    write_usuario_into_csv(nuevo_usuario, clave)

    return nuevo_usuario


def read_all_usuarios():
    usuarios = []

    if not os.path.exists(data_base):
        return usuarios

    with open(data_base, "r", newline="", encoding="utf-8") as archivo:
        reader = csv.DictReader(archivo)

        for row in reader:
            usuario = UsuarioID(
                id=int(row["id"]),
                nombre=row["nombre"],
                apellido=row["apellido"],
                correo=row["correo"],
                telefono=row["telefono"],
                activo=row["activo"].lower() == "true"
            )

            usuarios.append(usuario)

    return usuarios


# BUSCAR USUARIO POR CORREO
def buscar_usuario_por_correo(correo):
    if not os.path.exists(data_base):
        return None

    with open(data_base, "r", newline="", encoding="utf-8") as archivo:
        reader = csv.DictReader(archivo)

        for row in reader:
            if row["correo"].lower() == correo.lower():
                return row

    return None


# GUARDAR CAMBIOS SIN PERDER CONTRASEÑAS
def guardar_usuarios(usuarios):
    contrasenas = {}

    if os.path.exists(data_base):
        with open(data_base, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.DictReader(archivo)

            for row in reader:
                contrasenas[int(row["id"])] = row.get("contrasena", "")

    with open(data_base, "w", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=column_fields)
        writer.writeheader()

        for usuario in usuarios:
            datos = usuario.model_dump()
            datos["contrasena"] = contrasenas.get(usuario.id, "")
            writer.writerow(datos)


# ACTUALIZAR USUARIO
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


# ELIMINAR USUARIO
def eliminar_usuario(usuario_id: int):
    usuarios = read_all_usuarios()

    usuarios_actualizados = [
        usuario for usuario in usuarios
        if usuario.id != usuario_id
    ]

    if len(usuarios) == len(usuarios_actualizados):
        return False

    guardar_usuarios(usuarios_actualizados)
    return True


# DESACTIVAR USUARIO
def desactivar_usuario(usuario_id: int):
    usuarios = read_all_usuarios()

    for usuario in usuarios:
        if usuario.id == usuario_id:
            usuario.activo = False
            guardar_usuarios(usuarios)
            return True

    return False


# MOSTRAR USUARIOS INACTIVOS
def mostrar_usuarios_inactivos():
    usuarios = read_all_usuarios()

    return [
        usuario for usuario in usuarios
        if usuario.activo == False
    ]


def probar_csv():
    with open(data_base, "r", encoding="utf-8") as archivo:
        contenido = archivo.read()

    return contenido


preparar_csv()
