
import re
from pydantic import BaseModel, validator


class UsuarioBase(BaseModel):
    nombre: str
    apellido: str
    correo: str
    telefono: str
    activo: bool = True

    @validator("nombre", "apellido")
    def validar_nombre(cls, valor):
        valor = valor.strip()

        if not valor:
            raise ValueError("Este campo es obligatorio")

        if len(valor) < 2:
            raise ValueError("Debe tener mínimo 2 caracteres")

        return valor

    @validator("correo")
    def validar_correo(cls, valor):
        valor = valor.strip().lower()

        patron = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

        if not re.match(patron, valor):
            raise ValueError("Ingrese un correo electrónico válido")

        return valor

    @validator("telefono")
    def validar_telefono(cls, valor):
        valor = valor.strip()

        if not valor:
            raise ValueError("El teléfono es obligatorio")

        digitos = re.sub(r"\D", "", valor)

        if len(digitos) < 7 or len(digitos) > 15:
            raise ValueError("El teléfono debe tener entre 7 y 15 números")

        if not re.match(r"^[0-9+\-\s()]+$", valor):
            raise ValueError("El teléfono contiene caracteres no permitidos")

        return valor


class UsuarioID(UsuarioBase):
    id: int


class UsuarioRegistro(UsuarioBase):
    contrasena: str

    @validator("contrasena")
    def validar_contrasena(cls, valor):
        valor = valor.strip()

        if len(valor) < 6:
            raise ValueError("La contraseña debe tener mínimo 6 caracteres")

        return valor
