
import csv
from pathlib import Path

from models.compra import CompraBase, CompraID

DATA_BASE = Path(__file__).resolve().parent.parent / "compras.csv"

COLUMN_FIELDS = [
    "id",
    "usuario_id",
    "prenda_id",
    "vendedor_id",
    "cantidad",
    "precio_unitario",
    "fecha"
]


def auto_id():
    try:
        with open(DATA_BASE, "r", newline="", encoding="utf-8") as csvfile:
            reader = csv.reader(csvfile)
            ids = [
                int(row[0])
                for row in reader
                if row and row[0].isdigit()
            ]

            return max(ids, default=0) + 1

    except FileNotFoundError:
        return 1


def write_compra_into_csv(registrar: CompraID):
    with open(DATA_BASE, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=COLUMN_FIELDS
        )

        writer.writerow(registrar.model_dump())


def crear_compra(compra: CompraBase):
    nueva_compra = CompraID(
        id=auto_id(),
        **compra.model_dump()
    )

    write_compra_into_csv(nueva_compra)

    return nueva_compra


def read_all_compras():
    compras = []

    try:
        with open(DATA_BASE, "r", newline="", encoding="utf-8") as csvfile:
            reader = csv.reader(csvfile)

            for row in reader:
                if not row:
                    continue

                if len(row) < 5:
                    continue

                compras.append(
                    CompraID(
                        id=int(row[0]),
                        usuario_id=int(row[1]),
                        prenda_id=int(row[2]),
                        vendedor_id=int(row[3]),
                        cantidad=int(row[4]),
                        precio_unitario=float(row[5]) if len(row) > 5 and row[5] else 0,
                        fecha=row[6] if len(row) > 6 and row[6] else "Fecha no registrada"
                    )
                )

        return compras

    except FileNotFoundError:
        return []


def guardar_compras(compras):
    temporal = DATA_BASE.with_suffix(".tmp")

    with open(temporal, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=COLUMN_FIELDS
        )

        for compra in compras:
            writer.writerow(compra.model_dump())

    temporal.replace(DATA_BASE)


def actualizar_compra(compra_id: int, compra_actualizada: CompraBase):
    compras = read_all_compras()

    for indice, compra in enumerate(compras):
        if compra.id == compra_id:

            compras[indice] = CompraID(
                id=compra_id,
                **compra_actualizada.model_dump()
            )

            guardar_compras(compras)

            return True

    return False


def eliminar_compra(compra_id: int):
    compras = read_all_compras()

    compras_actualizadas = [
        compra
        for compra in compras
        if compra.id != compra_id
    ]

    if len(compras_actualizadas) == len(compras):
        return False

    guardar_compras(compras_actualizadas)

    return True
