# Fundamentos de Django para el Desarrollo Empresarial

## Características Fundamentales
Django es un framework web de alto nivel basado en Python que fomenta el desarrollo rápido y el diseño limpio y pragmático. Sigue el patrón de arquitectura MVT (Modelo-Vista-Template).

### Ventajas en el Entorno Empresarial
1.  **"Batteries Included":** Viene con autenticación, administración, mapas de sitio y RSS preintegrados, reduciendo el tiempo de desarrollo.
2.  **Seguridad:** Protege por defecto contra ataques comunes como SQL Injection, Cross-site Scripting (XSS) y Cross-site Request Forgery (CSRF).
3.  **Escalabilidad:** Diseñado para manejar alto tráfico, utilizado por empresas como Instagram y Pinterest.
4.  **ORM Potente:** Permite interactuar con la base de datos usando objetos Python en lugar de escribir SQL crudo.

### Comparación con otros Frameworks
* **Vs. Flask:** Flask es un micro-framework minimalista que requiere instalar extensiones para casi todo. Django es robusto y completo, ideal para proyectos empresariales grandes donde se necesita estandarización.
* **Vs. FastAPI:** FastAPI es excelente para APIs asíncronas modernas, pero Django ofrece un ecosistema más maduro para aplicaciones "monolíticas" que incluyen renderizado de HTML y gestión de usuarios desde el primer día.


Este repositorio contiene la solución al examen final de desarrollo web con Django. Es una aplicación empresarial básica que permite la gestión de tareas con control de usuarios.

## Características Implementadas
1.  **Fundamentos:** Investigación sobre Django y su uso empresarial (Explicado más arriba).
2.  **Configuración:** Estructura estándar creada con `django-admin`.
3.  **Base de Datos:** Modelo `Tarea` conectado a usuarios mediante `ForeignKey`.
4.  **Formularios:** Uso de `ModelForms` para la creación segura de datos.
5.  **Seguridad:** Sistema de Autenticación (Login/Logout) y protección de vistas con `@login_required`.
6.  **Administración:** Panel admin activado para gestión de usuarios y roles.

## Estructura del Proyecto
* `django_final/`: Configuración principal (settings, urls).
* `tareas/`: Aplicación principal.
    * `models.py`: Definición de la tabla de Tareas.
    * `views.py`: Lógica para listar y crear tareas.
    * `forms.py`: Definición del formulario de creación.
    * `templates/`: Archivos HTML dinámicos.

## Instalación y Ejecución

1.  Clonar el repositorio.
2.  Crear y activar entorno virtual.
3.  Instalar dependencias:
    ```bash
    pip install django
    ```
4.  Aplicar migraciones:
    ```bash
    python manage.py migrate
    ```
5.  Crear superusuario:
    ```bash
    python manage.py createsuperuser
    ```
6.  Ejecutar servidor:
    ```bash
    python manage.py runserver
    ```