# Proyecto: Comparación de Detección de Objetos con YOLO y Faster R-CNN

## Descripción

Este proyecto fue desarrollado para comparar dos enfoques de detección de objetos en Visión por Computadora: **YOLOv8** y **Faster R-CNN**. Se implementaron aplicaciones para el procesamiento de imágenes y video, analizando las diferencias entre ambos modelos mediante métricas de rendimiento y precisión.



## Objetivo

Comparar el comportamiento de los modelos **YOLOv8** y **Faster R-CNN** en tareas de detección de objetos sobre imágenes y video, evaluando su desempeño mediante métricas de velocidad, cantidad de detecciones y confianza promedio.



## Objetivos específicos

* Implementar detección de objetos con **Faster R-CNN** sobre imágenes.
* Implementar detección de objetos con **YOLOv8** sobre imágenes.
* Implementar detección de objetos con **Faster R-CNN** sobre video o simulación en tiempo real.
* Implementar detección de objetos con **YOLOv8** sobre video en tiempo real.
* Comparar ambos enfoques utilizando métricas de desempeño.
* Analizar las ventajas y limitaciones de cada arquitectura.



## Aplicaciones desarrolladas

### 1. Detección de objetos en imágenes con Faster R-CNN

**Modelo:** Faster R-CNN ResNet50 FPN

**Framework:** PyTorch

**Entrada:**

* Imagen

**Salida:**

* Bounding Boxes
* Clase detectada
* Confianza



### 2. Detección de objetos en imágenes con YOLOv8

**Modelo:** YOLOv8n

**Framework:** Ultralytics

**Entrada:**

* Imagen

**Salida:**

* Bounding Boxes
* Clase detectada
* Confianza



### 3. Detección de objetos en video

Se implementó la detección sobre video utilizando ambos enfoques para simular un sistema de detección en tiempo real.

Durante la ejecución se muestran las detecciones cuadro por cuadro y el rendimiento del sistema mediante **FPS (Frames por Segundo)**.



## Comparación de modelos

| Característica       | YOLOv8       | Faster R-CNN |
| -------------------- | ------------ | ------------ |
| Arquitectura         | Single Stage | Two Stage    |
| Velocidad            | Muy alta     | Baja         |
| Precisión            | Alta         | Muy alta     |
| Tiempo real          | Sí           | Limitado     |
| Tiempo de inferencia | Rápido       | Más lento    |



## Métricas evaluadas

### Aplicación de imágenes

Se registraron las siguientes métricas:

* Tiempo de inferencia.
* Objetos detectados.
* Confianza promedio.
* Calidad estimada de los *Bounding Boxes*.

### Aplicación de video

Se analizaron:

* FPS (*Frames por segundo*).
* Latencia.
* Estabilidad de detección.
* Número de objetos detectados por cuadro.



## Hallazgos

Los resultados obtenidos muestran diferencias importantes entre ambos modelos:

* **YOLOv8** ofrece una velocidad de inferencia significativamente mayor, siendo adecuado para aplicaciones en tiempo real.
* **Faster R-CNN** produce detecciones más conservadoras y con mayor confianza promedio, logrando una mejor precisión en la localización de objetos.
* En imágenes, la aplicación permite comparar cuantitativamente ambos modelos mediante métricas registradas para cada inferencia.
* En video, **YOLOv8** mantiene una tasa de cuadros por segundo suficiente para tiempo real, mientras que **Faster R-CNN** presenta mayor latencia debido a su arquitectura de dos etapas.



## Conclusiones

* **YOLOv8** es la alternativa más adecuada cuando se requiere procesamiento en tiempo real.
* **Faster R-CNN** proporciona una mayor precisión en la detección, aunque con un mayor costo computacional.
* La comparación evidencia el compromiso entre velocidad y precisión existente entre ambas arquitecturas.
* El desarrollo permitió analizar el comportamiento de detectores de una y dos etapas en escenarios de imágenes y video, cumpliendo con los objetivos planteados en la actividad.



## Tecnologías utilizadas

* Python
* Flask
* OpenCV
* PyTorch
* TorchVision
* Ultralytics YOLOv8



## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/SandraYana/Detecci-n-de-objetos.git
```

### 2. Ingresar al proyecto

```bash
cd Detecci-n-de-objetos
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
python web_app.py
```

### 5. Abrir en el navegador

```bash
http://127.0.0.1:5000
```
