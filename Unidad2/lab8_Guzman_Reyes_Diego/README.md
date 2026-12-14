# Lab 08 — Diego Guzmán Reyes

**Alumno: Diego Guzmán Reyes**

Aplicación de registro e inicio de sesión con Python, Tkinter, MySQL y MVC.

## Función de los cinco archivos

| Archivo | Responsabilidad |
| --- | --- |
| `models/connection_db.py` | Conectar y comprobar MySQL; antes `controllers/conection.py`. |
| `models/user_model.py` | Registrar y consultar usuarios mediante SQL parametrizado. |
| `controllers/auth_controller.py` | Validar formularios y conectar las vistas con el modelo. |
| `views/login_view.py` | Mostrar el formulario de acceso y sus mensajes. |
| `views/register_view.py` | Mostrar el formulario de registro y su ventana modal. |

`main.py` crea el modelo, la vista y el controlador, comprueba la base de datos e inicia el ciclo de Tkinter. `models/schema.sql` (antes `squema.sql`) crea la base y la tabla.

## Ejecución en Windows

1. Abre una terminal en `Unidad2/lab8_Guzman_Reyes_Diego`.
2. Instala las dependencias: `python -m pip install -r requirements.txt`.
3. Inicia MySQL (por ejemplo desde XAMPP).
4. Ejecuta el contenido de `models/schema.sql` en phpMyAdmin o MySQL Workbench. El nombre de la base es **login_mvc** y debe coincidir con la conexión.
5. La conexión predeterminada usa `localhost`, usuario `root` y contraseña vacía. Si tu servidor usa otros valores, configura las variables `DB_HOST`, `DB_USER`, `DB_PASSWORD` y `DB_NAME` antes de ejecutar. Ejemplo en PowerShell: `$env:DB_PASSWORD = "tu_clave"`.
6. Comprueba la conexión y las columnas: `python main.py --test-db`.
7. Ejecuta `python main.py`, selecciona **Registrarme**, crea una cuenta e inicia sesión con ella.

El nombre de usuario y el correo son únicos. Las contraseñas se guardan como hashes PBKDF2 con sal aleatoria. Si había cuentas con contraseñas en texto plano, sus contraseñas no son compatibles con esta versión: utiliza una cuenta nueva con otro nombre y correo para la prueba.

## Actividades de las vistas

Se personalizaron títulos, dimensiones, fondos, encabezados, etiquetas, campos y botones con una paleta violeta y fuente Segoe UI. El registro valida campos obligatorios, correo, longitud y confirmación de contraseña; evita abrir ventanas repetidas.

## Pruebas

Ejecuta `python -m unittest discover -s tests -v` para comprobar registro, hashing, acceso correcto e incorrecto, duplicados, configuración de conexión y validación del controlador con conexiones simuladas.

La comprobación real de MySQL se hace con `python main.py --test-db`; las pruebas simuladas no sustituyen esa comprobación. Para la prueba manual verifica también correo repetido, contraseña distinta, campos vacíos y cancelar/reabrir el registro.
