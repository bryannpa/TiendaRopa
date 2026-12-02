import csv

from models.prenda import PrendaBase, PrendaID

data_base = "prendas.csv"

column_fields = [
    "id", "tipo", "talla", "precio", "cantidad",
    "color", "vendedor_id", "imagen"
]


def auto_id():
    try:
        with open(data_base, "r", newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile, fieldnames=column_fields)
            max_id = max(int(row["id"]) for row in reader)
            return max_id + 1
    except (FileNotFoundError, ValueError):
        return 1


def write_prenda_into_csv(registrar: PrendaID):
    with open(data_base, mode="a", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)
        writer.writerow(registrar.model_dump())


def crear_prenda(prenda: PrendaBase):
    new_id = auto_id()
    new_prenda_id = PrendaID(id=new_id, **prenda.model_dump())
    write_prenda_into_csv(new_prenda_id)
    return new_prenda_id



def read_prenda():
    try:
        with open(data_base, "r", newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile, fieldnames=column_fields)
            prendas = []

            for row in reader:
                prenda = PrendaID(
                    id=int(row["id"]),
                    tipo=row["tipo"],
                    talla=row["talla"],
                    precio=float(row["precio"]),
                    cantidad=int(row["cantidad"]),
                    color=row["color"],
                    vendedor_id=int(row["vendedor_id"]),
                    imagen=row.get("imagen") or ""
                )

                prendas.append(prenda)

            return prendas

    except FileNotFoundError:
        return []



def actualizar_prenda(prenda_id: int, prenda_actualizada: PrendaBase):
    prendas = read_prenda()
    encontrada = False

    for i in range(len(prendas)):
        if prendas[i].id == prenda_id:
            prendas[i] = PrendaID(
                id=prenda_id,
                **prenda_actualizada.model_dump()
            )
            encontrada = True
            break

    if not encontrada:
        return False

    with open(data_base, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)

        for prenda in prendas:
            writer.writerow(prenda.model_dump())

    return True


def eliminar_prenda(prenda_id: int):
    prendas = read_prenda()
    prendas_actualizadas = []

    for prenda in prendas:
        if prenda.id != prenda_id:
            prendas_actualizadas.append(prenda)

    if len(prendas) == len(prendas_actualizadas):
        return False

    with open(data_base, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=column_fields)

        for prenda in prendas_actualizadas:
            writer.writerow(prenda.model_dump())

    return True


def buscar_prenda_por_id(prenda_id: int):
    prendas = read_prenda()

    for prenda in prendas:
        if prenda.id == prenda_id:
            return prenda

    return None


def buscar_prenda_por_nombre(nombre: str):
    prendas = read_prenda()
    resultados = []

    for prenda in prendas:
        if nombre.lower() in prenda.tipo.lower():
            resultados.append(prenda)

    return resultados
