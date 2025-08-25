# Rulkanis Web

Una página web para la comunidad de Rulkanis, que incluye blog, galería y características del juego.

## Características

- **Blog**: Noticias y actualizaciones sobre Rulkanis
- **Galería**: Colección de imágenes del juego
- **Características**: Información sobre las características del juego
- **Páginas principales**: Inicio, Cómo jugar y Acerca de

## Requisitos

- Python 3.11 o superior
- Django 4.2.4
- Otros requisitos listados en `requirements.txt`

## Instalación

1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/rulkanis_web.git
cd rulkanis_web
```

2. Crear un entorno virtual
```bash
python -m venv venv
```

3. Activar el entorno virtual

Windows:
```bash
.\venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

4. Instalar dependencias
```bash
pip install -r requirements.txt
```

5. Realizar las migraciones
```bash
python manage.py migrate
```

6. Crear un superusuario (opcional)
```bash
python manage.py createsuperuser
```

## Ejecución

Para ejecutar el servidor de desarrollo:
```bash
python manage.py runserver
```

El sitio estará disponible en `http://127.0.0.1:8000/`

## Estructura del Proyecto

- `blog/`: Aplicación para el blog
- `core/`: Aplicación principal con las páginas básicas
- `features/`: Aplicación para mostrar características del juego
- `gallery/`: Aplicación para la galería de imágenes
- `templates/`: Plantillas HTML
- `static/`: Archivos estáticos (CSS, JS, imágenes)
- `media/`: Archivos subidos por los usuarios

## Contribuir

Si deseas contribuir al proyecto, por favor:

1. Haz un Fork del repositorio
2. Crea una rama para tu característica (`git checkout -b feature/AmazingFeature`)
3. Haz commit de tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

[Agrega aquí tu tipo de licencia]
