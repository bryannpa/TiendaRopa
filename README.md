🛍️ WestShop
Tienda virtual de ropa
Aplicación web para consultar prendas, registrar compradores y vendedores, administrar productos y gestionar compras. El sistema está desarrollado con Python, FastAPI, Pydantic, HTML, CSS, JavaScript y archivos CSV.

Python · FastAPI · Pydantic · HTML · CSS · JavaScript · CSV · Uvicorn · Render
🎯 ¿Qué hace?
WestShop permite a los compradores crear una cuenta, iniciar sesión, explorar el catálogo, realizar compras y consultar su historial. También permite a los vendedores iniciar sesión y administrar las prendas que tienen registradas.

El proyecto separa la interfaz web, las rutas de la API, los modelos de validación y las funciones que leen y escriben los archivos CSV.
👥 Tipos de usuario
🛍️ Comprador
- Registrarse e iniciar sesión.
- Consultar las prendas disponibles.
- Realizar compras.
- Consultar las compras asociadas a su cuenta.
- Mantener una cuenta activa o desactivada.
🧑‍💼 Vendedor
- Registrarse e iniciar sesión.
- Consultar y administrar sus prendas.
- Registrar prendas con fotografía.
- Modificar la información de sus prendas.
- Eliminar las prendas asociadas a su cuenta.
✨ Características principales
- 🖥️ Interfaz web: páginas HTML para inicio, inicio de sesión, administración y compras.
- 🔐 Registro e inicio de sesión: flujos separados para compradores y vendedores.
- 🔑 Contraseñas protegidas: se almacenan mediante PBKDF2-HMAC-SHA256 con salt aleatorio.
- 👕 Catálogo de prendas: consulta de tipo, talla, precio, cantidad, color, vendedor e imagen.
- 🔎 Búsqueda de prendas: endpoint de búsqueda por coincidencia con el tipo de prenda.
- 🧑‍💼 Administración de productos: creación, consulta, modificación y eliminación de prendas.
- 🖼️ Carga de imágenes: admite JPG, PNG y WEBP, con un tamaño máximo de 5 MB.
- 🛒 Gestión de compras: registra comprador, prenda, vendedor, cantidad, precio unitario y fecha.
- 📦 Actualización de inventario: descuenta unidades al comprar y las devuelve al eliminar una compra.
- 📋 Historial de compras: consulta las compras de un comprador.
- 📘 Documentación automática: FastAPI genera la documentación interactiva en /docs.
🏗️ Arquitectura del sistema
La aplicación está organizada en capas. El navegador solicita páginas o consume la API; FastAPI recibe las solicitudes y las dirige al router correspondiente. Los routers utilizan modelos Pydantic y funciones de la carpeta data. Estas funciones consultan o actualizan los archivos CSV.
```mermaid
flowchart TD
    U["👤 Comprador o vendedor"] --> B["🌐 Navegador web"]
    B -->|Páginas HTML| F["FastAPI · main.py"]
    B -->|Solicitudes HTTP / API| F

    F --> R1["routers/usuario.py"]
    F --> R2["routers/vendedor.py"]
    F --> R3["routers/prenda.py"]
    F --> R4["routers/compra.py"]

    R1 --> M1["models/usuario.py"]
    R2 --> M2["models/vendedor.py"]
    R3 --> M3["models/prenda.py"]
    R4 --> M4["models/compra.py"]

    R1 --> D1["data/usuario.py"]
    R2 --> D2["data/vendedor.py"]
    R3 --> D3["data/prenda.py"]
    R4 --> D4["data/compra.py"]
    R4 --> D3

    D1 --> C1[("usuario.csv")]
    D2 --> C2[("vendedor.csv")]
    D3 --> C3[("prendas.csv")]
    D4 --> C4[("compras.csv")]

    F --> P["paginas/ · HTML"]
    F --> S["estilos/ · CSS"]
    F --> I["imagenes/ · archivos de imagen"]
```
Componentes de la arquitectura
Componente	Responsabilidad
main.py	Crea FastAPI, publica páginas y archivos estáticos e incluye los routers.
routers/	Recibe las solicitudes HTTP y ejecuta las operaciones de cada módulo.
models/	Define los modelos Pydantic y las validaciones de entrada.
data/	Contiene las funciones para leer, crear, actualizar y eliminar registros CSV.
paginas/	Contiene las páginas HTML.
estilos/	Contiene la hoja de estilos CSS.
imagenes/	Guarda las imágenes cargadas para las prendas.
Archivos CSV	Almacenan los registros de compradores, vendedores, prendas y compras.


🧩 Diagrama de clases y modelos
El siguiente diagrama representa los modelos Pydantic encontrados en el código. Las relaciones entre comprador, vendedor, prenda y compra se realizan mediante sus identificadores (usuario_id, vendedor_id y prenda_id).
```mermaid
classDiagram
    class UsuarioBase {
        +str nombre
        +str apellido
        +str correo
        +str telefono
        +bool activo
    }
    class UsuarioID {
        +int id
    }
    class UsuarioRegistro {
        +str contrasena
    }
    UsuarioBase <|-- UsuarioID
    UsuarioBase <|-- UsuarioRegistro

    class VendedorBase {
        +str nombre
        +str apellido
        +str correo
        +str telefono
    }
    class VendedorID {
        +int id
    }
    class VendedorRegistro {
        +str contrasena
    }
    VendedorBase <|-- VendedorID
    VendedorBase <|-- VendedorRegistro

    class PrendaBase {
        +str tipo
        +str talla
        +float precio
        +int cantidad
        +str color
        +int vendedor_id
        +str imagen
    }
    class PrendaID {
        +int id
    }
    class PrendaRespuesta {
        +str nombre_vendedor
    }
    PrendaBase <|-- PrendaID
    PrendaID <|-- PrendaRespuesta

    class CompraBase {
        +int usuario_id
        +int prenda_id
        +int vendedor_id
        +int cantidad
        +float precio_unitario
        +str fecha
    }
    class CompraID {
        +int id
    }
    class CompraRespuesta {
        +str usuario
        +str prenda
        +str vendedor
        +float total
    }
    CompraBase <|-- CompraID

    UsuarioID "1" <-- "0..*" CompraID : usuario_id
    VendedorID "1" <-- "0..*" PrendaID : vendedor_id
    VendedorID "1" <-- "0..*" CompraID : vendedor_id
    PrendaID "1" <-- "0..*" CompraID : prenda_id
```
Modelos de datos
Modelo	Campos principales
UsuarioBase	nombre, apellido, correo, telefono, activo
UsuarioID	hereda los campos anteriores y agrega id
UsuarioRegistro	hereda los campos de usuario y agrega contrasena
VendedorBase	nombre, apellido, correo, telefono
VendedorID	hereda los campos anteriores y agrega id
VendedorRegistro	hereda los campos de vendedor y agrega contrasena
PrendaBase	tipo, talla, precio, cantidad, color, vendedor_id, imagen
PrendaID	agrega id a los datos de la prenda
PrendaRespuesta	agrega nombre_vendedor
CompraBase	usuario_id, prenda_id, vendedor_id, cantidad, precio_unitario, fecha
CompraID	agrega id a los datos de la compra
CompraRespuesta	presenta los nombres del usuario, prenda y vendedor, además del total


Validaciones identificadas
- El nombre y apellido del comprador y vendedor son obligatorios y deben tener al menos dos caracteres.
- El correo se normaliza a minúsculas y se valida con una expresión regular.
- El teléfono debe contener entre 7 y 15 dígitos y caracteres permitidos.
- La contraseña de registro debe tener al menos 6 caracteres.
- La imagen de una prenda debe ser JPG, PNG o WEBP y no superar 5 MB.
- La cantidad solicitada en una compra debe ser mayor que cero y no superar las unidades disponibles.
🔄 Diagramas de actividades
1. Registro e inicio de sesión
```mermaid
flowchart TD
    A([Inicio]) --> B["Usuario abre la página de login"]
    B --> C["Selecciona comprador o vendedor"]
    C --> D["Ingresa correo y contraseña"]
    D --> E["Frontend envía solicitud al endpoint de login"]
    E --> F{"¿Credenciales válidas?"}
    F -->|No| G["Mostrar mensaje de error"]
    G --> D
    F -->|Sí| H{"Tipo de cuenta"}
    H -->|Comprador| I["Guardar datos de sesión del comprador"]
    H -->|Vendedor| J["Guardar datos de sesión del vendedor"]
    I --> K["Acceder a funciones de comprador"]
    J --> L["Acceder al panel de administración"]
    K --> M([Fin])
    L --> M
```
2. Proceso de compra
```mermaid
flowchart TD
    A([Inicio]) --> B["Comprador consulta el catálogo"]
    B --> C["Selecciona una prenda y cantidad"]
    C --> D["Envía la solicitud de compra"]
    D --> E["FastAPI valida el comprador"]
    E --> F{"¿Comprador activo?"}
    F -->|No| X["Responder con error"]
    F -->|Sí| G["Consultar la prenda"]
    G --> H{"¿Existe la prenda?"}
    H -->|No| X
    H -->|Sí| I{"¿Hay unidades suficientes?"}
    I -->|No| X
    I -->|Sí| J["Descontar unidades del inventario"]
    J --> K["Registrar la compra en compras.csv"]
    K --> L{"¿Se guardó correctamente?"}
    L -->|No| N["Restaurar inventario y responder error"]
    L -->|Sí| O["Responder con compra y total"]
    O --> P["Mostrar confirmación al comprador"]
    P --> Q([Fin])
    X --> Q
    N --> Q
```
☁️ Diagrama de despliegue
El repositorio de GitHub contiene el código fuente. Render despliega la aplicación ejecutando Uvicorn y FastAPI. El comprador o vendedor accede desde un navegador mediante la dirección pública del servicio.
```mermaid
flowchart LR
    U["💻 Navegador del usuario"] -->|"HTTPS"| R["☁️ Render"]
    G["🐙 GitHub · repositorio"] -->|"Despliegue desde main"| R
    R --> W["Uvicorn + FastAPI"]
    W --> H["Páginas HTML"]
    W --> API["Routers / API REST"]
    W --> CSV[("Archivos CSV")]
    W --> IMG[("Carpeta imagenes/")]
```
Aplicación publicada:
https://tiendaropa-wf70.onrender.com
Nota sobre persistencia: el proyecto utiliza archivos CSV y archivos de imagen en el sistema de archivos local del servicio. En el plan gratuito de Render, el sistema de archivos es efímero; los cambios guardados durante la ejecución pueden perderse al reiniciar o volver a desplegar el servicio. Para conservar los datos se recomienda una base de datos o almacenamiento persistente.

🗃️ Archivos de almacenamiento
Archivo	Contenido
usuario.csv	Identificador, nombre, apellido, correo, teléfono, estado y contraseña protegida del comprador.
vendedor.csv	Identificador, nombre, apellido, correo, teléfono y contraseña protegida del vendedor.
prendas.csv	Identificador, tipo, talla, precio, cantidad, color, vendedor e imagen.
compras.csv	Identificador, comprador, prenda, vendedor, cantidad, precio unitario y fecha.


Las contraseñas registradas por los flujos de registro se transforman antes de guardarse utilizando PBKDF2-HMAC-SHA256 con salt aleatorio. Los archivos CSV no son una base de datos relacional; las asociaciones se conservan mediante identificadores.
🔌 Endpoints de la API
Los endpoints están agrupados por router. La documentación interactiva se encuentra en /docs.
Usuarios — prefijo /usuario
Método	Ruta	Función
POST	/usuario/registro	Registrar comprador con contraseña
POST	/usuario/login	Iniciar sesión como comprador
POST	/usuario/	Crear usuario
GET	/usuario/	Listar compradores
PUT	/usuario/{usuario_id}	Actualizar comprador
DELETE	/usuario/{usuario_id}	Eliminar comprador
PUT	/usuario/desactivar/{usuario_id}	Desactivar comprador
GET	/usuario/inactivos	Listar compradores inactivos


Vendedores — prefijo /vendedor
Método	Ruta	Función
POST	/vendedor/registro	Registrar vendedor con contraseña
POST	/vendedor/login	Iniciar sesión como vendedor
POST	/vendedor/	Crear vendedor
GET	/vendedor/	Listar vendedores
PUT	/vendedor/{vendedor_id}	Actualizar vendedor
DELETE	/vendedor/{vendedor_id}	Eliminar vendedor


Prendas — prefijo /prenda
Método	Ruta	Función
POST	/prenda/	Registrar prenda con imagen
GET	/prenda/	Listar prendas
GET	/prenda/buscar/{nombre}	Buscar prendas por tipo
GET	/prenda/{prenda_id}	Consultar prenda por ID
PUT	/prenda/{prenda_id}	Modificar prenda
DELETE	/prenda/{prenda_id}	Eliminar prenda


Las operaciones de creación, modificación y eliminación de prendas requieren la cabecera X-Vendedor-Id y verifican que el vendedor corresponda a la prenda.
Compras — prefijo /compras
Método	Ruta	Función
POST	/compras/	Registrar compra y descontar inventario
GET	/compras/	Listar compras
GET	/compras/usuario/{usuario_id}	Consultar compras de un comprador
PUT	/compras/{compra_id}	Modificar compra y ajustar inventario
DELETE	/compras/{compra_id}	Eliminar compra y devolver unidades al inventario


Rutas de páginas y estado
Método	Ruta	Función
GET	/	Página principal
GET	/login	Página de inicio de sesión
GET	/administrar	Página de administración
GET	/compras	Página de compras
GET	/estado	Comprobar el estado de la aplicación
GET	/docs	Documentación interactiva de FastAPI


🖥️ Páginas web
Ruta	Archivo	Descripción
/	paginas/index.html	Página principal y catálogo
/login	paginas/login.html	Registro e inicio de sesión
/administrar	paginas/administrar.html	Administración de prendas y consulta de compradores
/compras	paginas/compras.html	Página de compras


📂 Estructura del proyecto
TiendaRopa/
│
├── data/
│   ├── compra.py
│   ├── prenda.py
│   ├── usuario.py
│   └── vendedor.py
│
├── enums/
│   └── id_type.py
│
├── estilos/
│   └── estilo.css
│
├── imagenes/
│
├── models/
│   ├── compra.py
│   ├── prenda.py
│   ├── usuario.py
│   └── vendedor.py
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
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
🚀 Instalación y ejecución
1. Clonar el repositorio
git clone https://github.com/bryannpa/TiendaRopa.git
cd TiendaRopa
2. Crear el entorno virtual
python -m venv venv
3. Activar el entorno virtual
Windows:
venv\Scripts\activate
Linux / macOS:
source venv/bin/activate
4. Instalar dependencias
pip install -r requirements.txt
5. Ejecutar la aplicación
uvicorn main:app --reload
6. Abrir en el navegador
- Página web: http://127.0.0.1:8000/
- Documentación API: http://127.0.0.1:8000/docs
- Estado del sistema: http://127.0.0.1:8000/estado
⚙️ Tecnologías utilizadas
Tecnología	Uso
Python	Lenguaje principal del backend
FastAPI	API y publicación de páginas
Pydantic	Modelos y validación de datos
HTML	Estructura de la interfaz
CSS	Estilos visuales
JavaScript	Interacciones y solicitudes a la API
CSV	Persistencia sencilla de registros
Uvicorn	Servidor ASGI
GitHub	Repositorio y control de versiones
Render	Despliegue del servicio web


🛣️ Mejoras futuras
- Incorporar una base de datos PostgreSQL para persistencia permanente.
- Crear un dashboard con indicadores y gráficas de ventas e inventario.
- Ampliar los filtros de búsqueda del catálogo.
- Incorporar pruebas automatizadas.
- Mejorar la gestión de sesiones y autorización de usuarios.
- Utilizar almacenamiento persistente para las imágenes de productos.
🎓 Objetivo académico
WestShop permite aplicar conceptos de programación en Python, programación orientada a módulos, validación de datos, desarrollo de API REST, interacción entre frontend y backend, manejo de archivos y despliegue de aplicaciones web.
WestShop — Tu estilo, tu tienda.
