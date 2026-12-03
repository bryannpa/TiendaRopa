🛍️ WestShop
Tienda virtual de ropa para la gestión de productos, compradores, vendedores y compras.

Desarrollada con **Python, FastAPI, HTML, CSS y JavaScript** como proyecto universitario.

**Python · FastAPI · HTML · CSS · JavaScript · CSV**

---

🎯 ¿Qué hace?

WestShop es una aplicación web que permite administrar una tienda virtual de ropa. Los compradores pueden consultar las prendas disponibles, realizar compras y revisar su historial. Los vendedores pueden ingresar a un panel de administración para gestionar los productos de la tienda.

La aplicación cuenta con dos tipos de usuarios: compradores y vendedores, cada uno con funciones diferentes.

📑 Módulos principales

| 🛍️ Productos | 👤 Usuarios | 🧑‍💼 Vendedores | 💳 Compras |
|---|---|---|---|
| Registro y administración de prendas | Registro e inicio de sesión | Acceso al área administrativa | Registro y consulta de compras |

✨ Características

- 🖥️ **Interfaz web:** página principal con diseño visual para presentar la tienda.
- 🔐 **Inicio de sesión:** acceso para compradores y vendedores.
- 🛍️ **Catálogo de productos:** consulta de prendas disponibles.
- 👕 **Gestión de prendas:** registro, consulta, modificación y eliminación de productos.
- 🛒 **Compras:** permite realizar compras de las prendas disponibles.
- 📋 **Historial de compras:** los compradores pueden consultar sus compras realizadas.
- 🧑‍💼 **Administración:** los vendedores cuentan con una sección para gestionar los productos.
- 🖼️ **Imágenes:** almacenamiento y visualización de imágenes de los productos.
- 📡 **API REST:** rutas desarrolladas con FastAPI para gestionar la información.
- 📘 **Documentación automática:** documentación de las rutas disponible mediante Swagger.
- 📁 **Almacenamiento CSV:** los datos se organizan en archivos separados para usuarios, vendedores, prendas y compras.

👥 Tipos de usuario

🛍️ Comprador
- Crear una cuenta e iniciar sesión.
- Explorar el catálogo de prendas.
- Consultar información y precios de los productos.
- Realizar compras.
- Consultar el historial de compras.

 🧑‍💼 Vendedor
- Iniciar sesión como vendedor.
- Acceder al panel de administración.
- Registrar nuevas prendas.
- Consultar productos.
- Modificar información de las prendas.
- Eliminar productos.

🚀 Instalación y ejecución

1. Clonar el repositorio

```bash
git clone https://github.com/bryannpa/TiendaRopa.git
```

 2. Entrar a la carpeta

```bash
cd TiendaRopa
```

 3. Crear un entorno virtual

```bash
python -m venv venv
```

 4. Activar el entorno virtual

En Windows:

```bash
venv\Scripts\activate
```

En Linux o Mac:

```bash
source venv/bin/activate
```

5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

6. Ejecutar la aplicación

```bash
uvicorn main:app --reload
```

🔗 Accesos

| Recurso | Dirección |
|---|---|
| 🖥️ Página principal | http://127.0.0.1:8000/ |
| 🔐 Inicio de sesión | http://127.0.0.1:8000/login |
| 🧑‍💼 Administración | http://127.0.0.1:8000/administrar |
| 🛒 Compras | http://127.0.0.1:8000/compras |
| 📘 Documentación API | http://127.0.0.1:8000/docs |
| ⚙️ Estado del sistema | http://127.0.0.1:8000/estado |

🌐 Proyecto publicado

La aplicación está desplegada en Render y puede consultarse desde cualquier dispositivo con conexión a internet.

**Enlace:** https://tiendaropa-wf70.onrender.com

📂 Estructura del proyecto

```text
TiendaRopa/
│
├── data/
│   ├── compra.py
│   ├── prenda.py
│   ├── usuario.py
│   └── vendedor.py
│
├── enums/
│
├── estilos/
│
├── imagenes/
│
├── models/
│
├── paginas/
│   ├── index.html
│   ├── login.html
│   ├── administrar.html
│   └── compras.html
│
├── routers/
│   ├── compra.py
│   ├── prenda.py
│   ├── usuario.py
│   └── vendedor.py
│
├── compras.csv
├── prendas.csv
├── usuario.csv
├── vendedor.csv
│
├── main.py
├── requirements.txt
└── README.md
```
📁 Almacenamiento de información

WestShop utiliza archivos CSV para organizar la información de la tienda.

| Archivo | Información almacenada |
|---|---|
| `usuario.csv` | Datos de los compradores |
| `vendedor.csv` | Datos de los vendedores |
| `prendas.csv` | Información de las prendas |
| `compras.csv` | Registro de las compras |

🔌 Rutas principales de la aplicación

| Método | Ruta | Función |
|---|---|---|
| GET | `/` | Mostrar página principal |
| GET | `/login` | Mostrar inicio de sesión |
| GET | `/administrar` | Mostrar panel de administración |
| GET | `/compras` | Mostrar página de compras |
| GET | `/estado` | Consultar estado de la aplicación |
| GET | `/docs` | Consultar documentación de la API |

Los módulos de la API están organizados por medio de routers:

- `/usuario`: operaciones relacionadas con compradores.
- `/vendedor`: operaciones relacionadas con vendedores.
- `/prenda`: operaciones relacionadas con prendas.
- `/compras`: operaciones relacionadas con compras.

⚙️ Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python | Lenguaje de programación principal |
| FastAPI | Desarrollo del servidor y API |
| HTML | Estructura de las páginas |
| CSS | Diseño y estilos visuales |
| JavaScript | Funciones e interacciones |
| CSV | Almacenamiento de información |
| Uvicorn | Servidor para ejecutar la aplicación |
| Render | Despliegue de la aplicación |
| GitHub | Control de versiones y almacenamiento del código |

🎯 Objetivo del proyecto

El objetivo de WestShop es desarrollar una tienda virtual que facilite la consulta y compra de prendas de vestir, ofreciendo herramientas para que los compradores puedan realizar sus compras y los vendedores puedan administrar los productos disponibles.

👨‍💻 Autoría

Proyecto académico desarrollado para la aplicación de conocimientos de programación, desarrollo web, gestión de datos y creación de API REST.

---

**WestShop – Tu estilo, tu tienda.**
