# 📚 PDF Organizador

Aplicación de escritorio en Python para organizar archivos PDF por categorías.
Permite registrar libros/documentos con ID, nombre, categoría y ruta del archivo.

---

## 🎯 Objetivo del Proyecto

Practicar:

- Programación orientada a objetos
- Separación de responsabilidades
- Manejo de JSON
- Uso de Tkinter
- Flujo de trabajo profesional con Git

---

## 📁 Estructura del Proyecto

pdf-organizer/
│
├── main.py
├── data/
│   └── libros.json
│
├── models/
│   └── libro.py
│
├── services/
│   └── gestor.py
│
├── ui/
│   └── app.py
│
└── README.md

---

## 🧠 Arquitectura

- models → Representan las entidades (Libro)
- services → Lógica del negocio (CRUD, manejo de JSON)
- ui → Interfaz gráfica (Tkinter)
- data → Persistencia en archivo JSON

---

## ⚙️ Cómo ejecutar

1. Clonar repositorio:
   git clone https://github.com/tu-usuario/pdf-organizer.git

2. Entrar al proyecto:
   cd pdf-organizer

3. Ejecutar:
   python main.py

---

## 📝 Convención de Commits

Se usa estilo semántico:

- feat: Nueva funcionalidad
- fix: Corrección de errores
- refactor: Mejora interna sin cambiar funcionalidad
- docs: Cambios en documentación
- style: Cambios de formato
- test: Agregar o modificar pruebas

Ejemplos:

feat: agregar clase Libro
feat: implementar carga desde JSON
fix: corregir error al eliminar libro
refactor: separar lógica de UI y servicios

NO usar mensajes como:
- "arreglos"
- "cambios"
- "xd"
- "ahora si"

---

## 🌿 Flujo de Trabajo con Git

### 1️⃣ Crear rama para nueva funcionalidad

git checkout -b feature/nombre-funcionalidad

Ejemplo:
git checkout -b feature/agregar-libro

---

### 2️⃣ Trabajar y hacer commits pequeños

Hacer commits frecuentes y claros.

---

### 3️⃣ Subir rama

git push origin feature/agregar-libro

---

### 4️⃣ Crear Pull Request

- Explicar qué se hizo
- Explicar qué problema resuelve
- Indicar si rompe algo

---

### 5️⃣ Merge

Una vez revisado:
Merge → main

---

## 📌 Reglas del Proyecto

- No mezclar lógica con interfaz
- No hardcodear categorías
- Mantener código documentado
- Hacer commits pequeños y claros
- Mantener estructura organizada

---

## 🚀 Versión actual

v1.0 - CRUD básico funcionando
