

\# Gestión Urbana Propiedades



Proyecto académico desarrollado para la asignatura APTC106 - Taller de Desarrollo Web y Móvil, Universidad Andrés Bello.



\## Descripción



Aplicación web para consultar y administrar propiedades inmobiliarias. Incluye un catálogo visual, formularios de registro y edición, confirmación de eliminación e inicio de sesión.



\## Tecnologías



\- Python 3.13

\- Django 5.2

\- HTML y CSS

\- SQLite



\## Funcionalidades



\- Consulta pública del catálogo de propiedades.

\- Registro, edición y eliminación de inmuebles para usuarios autorizados.

\- Autenticación de usuarios.

\- Validaciones de arriendo y superficie.

\- Persistencia local de información.



\## Ejecución local (Windows)



1\. Descargar el repositorio y abrir su carpeta en PowerShell.

2\. Crear el entorno virtual:



&#x20;  py -m venv .venv



3\. Instalar las dependencias:



&#x20;  .\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt



4\. Crear el archivo privado .env con una clave nueva:



&#x20;  .\\.venv\\Scripts\\python.exe -c "from django.core.management.utils import get\_random\_secret\_key; from pathlib import Path; Path('.env').write\_text('DJANGO\_SECRET\_KEY=' + get\_random\_secret\_key() + '\\n', encoding='utf-8')"



5\. Preparar la base de datos:



&#x20;  .\\.venv\\Scripts\\python.exe manage.py migrate



6\. Crear un usuario administrador:



&#x20;  .\\.venv\\Scripts\\python.exe manage.py createsuperuser



7\. Iniciar la aplicación:



&#x20;  .\\.venv\\Scripts\\python.exe manage.py runserver



8\. Abrir http://127.0.0.1:8000/ en el navegador.



La base de datos local y el archivo .env no se incluyen en el repositorio. Las propiedades de demostración se pueden registrar desde la aplicación.



\## Estado del proyecto



Prototipo académico ejecutado localmente. La integración móvil, las mejoras de funcionalidades y el despliegue de producción corresponden a futuras etapas.



