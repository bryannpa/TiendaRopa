
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from routers import prenda, usuario, vendedor, compra

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="WestShop",
    description="Tienda virtual de ropa WestShop",
    version="1.0.0"
)

app.mount(
    "/imagenes",
    StaticFiles(directory=BASE_DIR / "imagenes"),
    name="imagenes"
)

app.mount(
    "/estilos",
    StaticFiles(directory=BASE_DIR / "estilos"),
    name="estilos"
)


@app.get("/")
def inicio():
    return FileResponse(BASE_DIR / "paginas" / "index.html")


@app.get("/login")
def login():
    return FileResponse(BASE_DIR / "paginas" / "login.html")


@app.get("/administrar")
def administrar():
    return FileResponse(BASE_DIR / "paginas" / "administrar.html")


@app.get("/compras")
def pagina_compras():
    return FileResponse(BASE_DIR / "paginas" / "compras.html")


app.include_router(
    prenda.router,
    prefix="/prenda",
    tags=["Prendas"]
)

app.include_router(
    usuario.router,
    prefix="/usuario",
    tags=["Usuarios"]
)

app.include_router(
    vendedor.router,
    prefix="/vendedor",
    tags=["Vendedores"]
)

app.include_router(
    compra.router,
    prefix="/compras",
    tags=["Compras"]
)


@app.get("/estado")
def estado():
    return {"mensaje": "WestShop está funcionando correctamente"}


if __name__ == "__main__":
    import uvicorn

    puerto = int(os.environ.get("PORT", 8000))

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=puerto
    )
