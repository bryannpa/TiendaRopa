import csv
from models.compra import CompraBase, CompraID
from models.prenda import PrendaBase

data_base = "compras.csv"
column_fields = ["id", "usuario_id", "prenda_id","vendedor_id", "cantidad"]

def auto_id():
    try:
        with open(data_base, "r", newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile, fieldnames=column_fields)
            max_id = max(int(row["id"])for row in reader)
            return max_id + 1
    except (FileNotFoundError, ValueError):
        return 1

def write_compra_into_csv(registrar: CompraID):
    with open(data_base, mode="a", newline="",encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)
        writer.writerow(registrar.model_dump())

def crear_compra(compra: CompraBase):
    new_id = auto_id()
    new_compra_ID = CompraID(id=new_id, **compra.model_dump())
    write_compra_into_csv(new_compra_ID)
    return new_compra_ID

def read_all_compras():
    try:
        with open(data_base, "r", newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile, fieldnames=column_fields)
            compras = []

            for row in reader:
                compra = CompraID(
                    id=int(row["id"]),
                    usuario_id=int(row["usuario_id"]),
                    prenda_id=int(row["prenda_id"]),
                    vendedor_id=int(row["vendedor_id"]),
                    cantidad=int(row["cantidad"])
                )
                compras.append(compra)
            return compras
    except FileNotFoundError:
        return []

def actualizar_compra(compra_id: int, compra_actualizada: CompraBase):
    compras = read_all_compras()
    encontrado = False

    for i in range(len(compras)):
        if compras[i].id == compra_id:
            compras[i] = CompraID(
                id=compra_id,
                **compra_actualizada.model_dump()
            )
            encontrado = True
            break

    if not encontrado:
        return False

    with open(data_base, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)

        for compra in compras:
            writer.writerow(compra.model_dump())

    return True


def eliminar_compra(compra_id: int):
    compras = read_all_compras()
    compras_actualizadas = []

    for compra in compras:
        if compra.id != compra_id:
            compras_actualizadas.append(compra)

    if len(compras) == len(compras_actualizadas):
        return False

    with open(data_base, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)

        for compra in compras_actualizadas:
            writer.writerow(compra.model_dump())

    return True

def buscar_prenda_por_id(prenda_id: int):
    prendas = read_prenda()

    for prenda in prendas:
        if prenda.id == prenda_id:
            return prenda

    return None