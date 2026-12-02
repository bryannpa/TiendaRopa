
import csv
import hashlib
import secrets

from models.vendedor import VendedorBase, VendedorID, VendedorRegistro

data_base = "vendedor.csv"

column_fields = [
    "id",
    "nombre",
    "apellido",
    "correo",
    "telefono",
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



def read_all_vendedores():
    vendedores = []

    try:
        with open(data_base, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.DictReader(
                archivo,
                fieldnames=column_fields
            )

            for row in reader:
                if not row.get("id") or not row["id"].isdigit():
                    continue

                vendedor = VendedorID(
                    id=int(row["id"]),
                    nombre=row["nombre"],
                    apellido=row["apellido"],
                    correo=row["correo"],
                    telefono=row["telefono"]
                )

                vendedores.append(vendedor)

    except FileNotFoundError:
        return []

    return vendedores


def auto_id():
    vendedores = read_all_vendedores()

    if not vendedores:
        return 1

    return max(vendedor.id for vendedor in vendedores) + 1


def guardar_vendedores(vendedores, contrasenas):
    with open(data_base, "w", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(
            archivo,
            fieldnames=column_fields
        )

        for vendedor in vendedores:
            datos = vendedor.model_dump()
            datos["contrasena"] = contrasenas.get(vendedor.id, "")

            writer.writerow(datos)



def crear_vendedor(vendedor: VendedorBase):
    nuevo_vendedor = VendedorID(
        id=auto_id(),
        **vendedor.model_dump()
    )

    with open(data_base, "a", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(
            archivo,
            fieldnames=column_fields
        )

        datos = nuevo_vendedor.model_dump()
        datos["contrasena"] = ""

        writer.writerow(datos)

    return nuevo_vendedor


# REGISTRAR VENDEDOR CON CONTRASEÑA
def crear_vendedor_con_contrasena(vendedor: VendedorRegistro):
    datos = vendedor.model_dump(exclude={"contrasena"})

    nuevo_vendedor = VendedorID(
        id=auto_id(),
        **datos
    )

    clave = proteger_contrasena(vendedor.contrasena)

    with open(data_base, "a", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(
            archivo,
            fieldnames=column_fields
        )

        datos_guardar = nuevo_vendedor.model_dump()
        datos_guardar["contrasena"] = clave

        writer.writerow(datos_guardar)

    return nuevo_vendedor


# BUSCAR VENDEDOR POR CORREO
def buscar_vendedor_por_correo(correo):
    try:
        with open(data_base, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.DictReader(
                archivo,
                fieldnames=column_fields
            )

            for row in reader:
                if not row.get("id") or not row["id"].isdigit():
                    continue

                if row["correo"].lower() == correo.lower():
                    return row

    except FileNotFoundError:
        return None

    return None


# ACTUALIZAR VENDEDOR
def actualizar_vendedor(vendedor_id: int, vendedor_actualizado: VendedorBase):
    vendedores = read_all_vendedores()
    contrasenas = {}

    try:
        with open(data_base, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.DictReader(
                archivo,
                fieldnames=column_fields
            )

            for row in reader:
                if row.get("id") and row["id"].isdigit():
                    contrasenas[int(row["id"])] = row.get("contrasena", "")

    except FileNotFoundError:
        return False

    for i in range(len(vendedores)):
        if vendedores[i].id == vendedor_id:
            vendedores[i] = VendedorID(
                id=vendedor_id,
                **vendedor_actualizado.model_dump()
            )

            guardar_vendedores(vendedores, contrasenas)
            return True

    return False



def eliminar_vendedor(vendedor_id: int):
    vendedores = read_all_vendedores()
    contrasenas = {}

    try:
        with open(data_base, "r", newline="", encoding="utf-8") as archivo:
            reader = csv.DictReader(
                archivo,
                fieldnames=column_fields
            )

            for row in reader:
                if row.get("id") and row["id"].isdigit():
                    contrasenas[int(row["id"])] = row.get("contrasena", "")

    except FileNotFoundError:
        return False

    vendedores_actualizados = [
        vendedor for vendedor in vendedores
        if vendedor.id != vendedor_id
    ]

    if len(vendedores) == len(vendedores_actualizados):
        return False

    guardar_vendedores(vendedores_actualizados, contrasenas)

    return True
