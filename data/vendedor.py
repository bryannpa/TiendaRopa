import csv

from models.vendedor import VendedorBase, VendedorID

data_base = "vendedor.csv"
column_fields = ["id", "nombre", "apellido", "correo", "telefono"]

def  auto_id():
    try:
        with open(data_base,"r", newline="",encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile, fieldnames=column_fields)
            max_id = max (int(row["id"])for row in reader)
            return max_id + 1
    except (FileNotFoundError, ValueError):
        return 1

def write_vendedor_into_csv(registrar: VendedorID):
    with open (data_base, mode="a",newline="",encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)
        writer.writerow(registrar.model_dump())

def crear_vendedor(vendedor: VendedorBase):
    new_id = auto_id()
    new_vendedor_ID = VendedorID(id=new_id, **vendedor.model_dump())
    write_vendedor_into_csv(new_vendedor_ID)
    return new_vendedor_ID

def read_all_vendedores():
    try:
        with open(data_base, "r", newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile, fieldnames=column_fields)
            return [
                VendedorID(
                    id=int(row["id"]),
                    nombre=row["nombre"],
                    apellido=row["apellido"],
                    correo=row["correo"],
                    telefono=row["telefono"]
                )
                for row in reader
            ]
    except FileNotFoundError:
        return []


def actualizar_vendedor(vendedor_id: int, vendedor_actualizado: VendedorBase):
    vendedores = read_all_vendedores()
    encontrado = False

    for i in range(len(vendedores)):
        if vendedores[i].id == vendedor_id:
            vendedores[i] = VendedorID(
                id=vendedor_id,
                **vendedor_actualizado.model_dump()
            )
            encontrado = True
            break

    if not encontrado:
        return False

    with open(data_base, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)

        for vendedor in vendedores:
            writer.writerow(vendedor.model_dump())

    return True


def eliminar_vendedor(vendedor_id: int):
    vendedores = read_all_vendedores()
    vendedores_actualizados = []

    for vendedor in vendedores:
        if vendedor.id != vendedor_id:
            vendedores_actualizados.append(vendedor)

    if len(vendedores) == len(vendedores_actualizados):
        return False

    with open(data_base, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)

        for vendedor in vendedores_actualizados:
            writer.writerow(vendedor.model_dump())

    return True
