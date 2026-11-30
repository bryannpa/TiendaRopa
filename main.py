from fastapi import FastAPI
from starlette.responses import HTMLResponse

from routers import prenda, usuario, vendedor, compra
from fastapi.staticfiles import  StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

app.mount("/estilos", StaticFiles(directory="estilos"), name="estilos")

@app.get("/", response_class=FileResponse)
def inicio():
    return FileResponse("index.html")

app.include_router(
    router=prenda.router,
    prefix="/prenda",
    tags=["prenda"],
)

app.include_router(
    router=usuario.router,
    prefix="/usuario",
    tags=["usuario"],
)

app.include_router(
    router=vendedor.router,
    prefix="/vendedor",
    tags=["vendedor"],
)

app.include_router(
    router=compra.router,
    prefix="/compras",
    tags=["compras"],
)