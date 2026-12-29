# Sistema de Gestión de Mascotas — CRUD en Flask & SQLite

Aplicación web CRUD desarrollada en **Python (Flask)** con base de datos **SQLite** para el registro y administración de mascotas a medida que ingresan.

## 🚀 Características principales
- **Registro de mascotas (Create):** Formulario para ingresar los datos de cada nueva mascota.
- **Consulta de registros (Read):** Visualización ordenada de las mascotas registradas.
- **Actualización de información (Update):** Edición de datos existentes de forma sencilla.
- **Eliminación de registros (Delete):** Borrado de registros que ya no se requieran en el sistema.
- **Persistencia local:** Almacenamiento estructurado mediante base de datos SQLite (`mascotas.db`).

## 🛠️ Tecnologías utilizadas
- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3
- **Base de datos:** SQLite

## 📁 Estructura del proyecto
```text
├── static/          # Archivos estáticos (hojas de estilo CSS e imágenes)
├── templates/       # Plantillas HTML renderizadas por Flask
├── app.py           # Archivo principal de la aplicación y rutas Flask
└── mascotas.db      # Base de datos SQLite con los registros
