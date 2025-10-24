# TP Docker – Opción B  
**Estudiante:** Yael Pilar Luque  
**Materia:** Desarrollo de Software
**Comision:** S32

---

## Descripción general
Este trabajo práctico consiste en crear una **imagen Docker funcional** y publicarla en **Docker Hub**.  
Para este TP elegí la **Opción B**, que implica generar una pequeña aplicación (sin integrar al proyecto principal) y aprender a construir, ejecutar y publicar imágenes en Docker.

La aplicación es un ejemplo simple en **Python + Flask** que devuelve un mensaje en el navegador:  
> “¡Hola desde Docker! Este es mi Trabajo Practico para desarrollo S32”

---

## Archivos del proyecto
Estructura del proyecto:

```

tp-docker/
├── app.py
├── requirements.txt
└── Dockerfile

````


### Dockerfile

```Dockerfile
# Imagen base de Python
FROM python:3.11-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar e instalar dependencias
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copiar el resto de los archivos
COPY . .

# Exponer el puerto 5000
EXPOSE 5000

# Comando para ejecutar la aplicación
CMD ["python", "app.py"]
```

---

## Comandos utilizados

### 1 - Construcción de la imagen

Construí la imagen a partir del Dockerfile:

```bash
docker build -t miusuario/tp-docker:1.0 .
```

(En mi caso inicial usé `miusuario`, después cambié a mi usuario real de Docker Hub: `yaelpilarluque`)

---

### 2 - Ejecución local para prueba

Ejecuté el contenedor mapeando el puerto 5000:

```bash
docker run -p 5000:5000 yaelpilarluque/tp-docker:1.0
```

Después abrí el navegador en:
[http://localhost:5000](http://localhost:5000)

Y comprobé que la app devolvía el mensaje correctamente.

---

### 3 - Login en Docker Hub

Inicié sesión desde la terminal con el método web:

```bash
docker login
```

Docker mostró un código de activación y lo ingresé en:
[https://login.docker.com/activate](https://login.docker.com/activate)

---

### 4 - Etiquetado y publicación de la imagen

Tagueé la imagen con mi usuario de Docker Hub:

```bash
docker tag miusuario/tp-docker:1.0 yaelpilarluque/tp-docker:latest
```

Y la subí al repositorio público:

```bash
docker push yaelpilarluque/tp-docker:latest
```

---

## Ejecución desde cualquier equipo

Una vez publicada, cualquier persona puede ejecutar la imagen sin descargar el proyecto:

```bash
docker run -p 5000:5000 yaelpilarluque/tp-docker
```

Abrir el navegador en
[http://localhost:5000](http://localhost:5000)

---

## Imagen pública en Docker Hub

[https://hub.docker.com/r/yaelpilarluque/tp-docker](https://hub.docker.com/r/yaelpilarluque/tp-docker)

---

