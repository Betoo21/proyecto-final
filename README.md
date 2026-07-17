# ConectarHR

## Descripción

ConectarHR es una aplicación web desarrollada con Django como proyecto final del curso de Python en Coderhouse.

La idea del proyecto es conectar empresas con personas que buscan trabajo. Los empleadores pueden publicar ofertas laborales y los usuarios pueden ver esas ofertas y postularse enviando su currículum.

Durante el desarrollo del proyecto puse en práctica distintos conceptos aprendidos en el curso, como autenticación de usuarios, relaciones entre modelos, formularios, panel de administración y manejo de archivos.

---

## Repositorio

Repositorio del proyecto:

**https://github.com/Betoo21/proyecto-final.git**

---

## Presentación

Presentación del proyecto (Google Slides):

**https://docs.google.com/presentation/d/1NPF9KGwJfZ9i3us-XzXcO8Bf-S2_mbEXdJGWMvcXOl8/edit?usp=sharing**

---

## Despliegue

La aplicación se encuentra desplegada en Render:

[**https://proyecto-final-1-mnra.onrender.com/**](https://proyecto-final-1-mnra.onrender.com/)

---

## Funcionalidades

* Registro de usuarios.
* Inicio y cierre de sesión.
* Edición de perfil.
* Gestión de empleadores.
* Publicación de ofertas laborales.
* Visualización de ofertas disponibles.
* Postulación a ofertas mediante la carga de un currículum.
* Panel de administración de Django para gestionar usuarios, empleadores, ofertas y postulaciones.

---

## Tecnologías utilizadas

* Python
* Django
* HTML
* CSS
* SQLite3

---

## Instalación

1. Clonar el repositorio

```bash
git clone https://github.com/Betoo21/proyecto-final.git
```

2. Ingresar a la carpeta del proyecto

```bash
cd proyecto-final
```

3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

4. Aplicar las migraciones

```bash
python manage.py migrate
```

5. Crear un superusuario (opcional)

```bash
python manage.py createsuperuser
```

6. Ejecutar el servidor

```bash
python manage.py runserver
```

Luego abrir en el navegador:

```
http://127.0.0.1:8000/
```

---

## Panel de administración

Para acceder al panel de administración ingresar a:

```
http://127.0.0.1:8000/admin/
```

---

## Estado del proyecto

Actualmente la aplicación permite:

* Registrar usuarios.
* Iniciar y cerrar sesión.
* Editar el perfil.
* Crear un empleador.
* Publicar ofertas laborales.
* Visualizar ofertas.
* Postularse enviando un currículum.
* Administrar la información desde el panel de Django.

---

## Autor

Proyecto desarrollado por **Burgos Tomas** como trabajo final del curso de Python con Django de Coderhouse.

