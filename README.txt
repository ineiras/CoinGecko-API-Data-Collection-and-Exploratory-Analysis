# 🧪 Cripto Exploración — Proyecto de Práctica con API y Análisis de Datos

Este proyecto no tiene fines académicos ni comerciales, sino que fue desarrollado con el objetivo de **practicar cómo interactuar con una API externa**, extraer datos relevantes y realizar un **análisis exploratorio básico**.

La idea principal es poder **familiarizarse con el proceso completo**: desde la recopilación de datos hasta su análisis, pasando por una estructura de proyecto organizada y clara.

---

## 🎯 Objetivo

- Practicar la conexión y uso de una API externa.
- Obtener datos en formato `.csv`.
- Realizar un análisis descriptivo y exploratorio sencillo.
- Visualizar la composición y distribución básica de los datos sin entrar demasiado en profundidad.

Este proyecto busca responder preguntas simples del tipo:  
> “¿Qué hay en los datos?”, “¿Cómo están distribuidos?”, “¿Qué relaciones básicas se pueden observar?”

---

## 📁 Estructura del Proyecto

El proyecto está organizado de la siguiente forma:

```
├── data/
│   ├── figures/       # Gráficos generados desde el notebook
│   └── raw_data/      # Archivos CSV descargados desde la API
│
├── env/               # Entorno virtual del proyecto (opcional para aislamiento)
│
├── notebooks/
│   └── análisis.ipynb # Notebook principal con el análisis exploratorio
│
├── scripts/
│   └── fetch_data.py  # Script utilizado para obtener los datos desde la API
│
├── requirements.txt   # Dependencias necesarias para ejecutar el proyecto
```

---

## ⚙️ Requisitos

Para instalar los paquetes necesarios, puedes usar el siguiente comando:

```bash
pip install -r requirements.txt
```

---

## 🚀 Cómo usar

1. Ejecuta el script en `scripts/fetch_data.py` para obtener los datos desde la API.
2. Revisa los CSV generados en `data/raw_data/`.
3. Abre el notebook en `notebooks/` para explorar los datos y visualizar los resultados.
4. Los gráficos generados se guardan automáticamente en `data/figures/`.

---

## 📌 Notas

- El análisis es superficial y tiene como único propósito **entender mejor la estructura básica de los datos**.
- Este proyecto es ideal como punto de partida para análisis más avanzados o para experimentar con técnicas de visualización.

---

## 🧑‍💻 Autor

Este proyecto fue realizado con fines de práctica personal y aprendizaje.