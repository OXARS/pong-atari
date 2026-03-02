🎮 ATARI PONG – Proyecto Integrador
<p align="center"> <img src="https://img.shields.io/badge/Autor-Oscar%20Caisatoa-blue?style=for-the-badge"> <img src="https://img.shields.io/badge/Curso-Programación-orange?style=for-the-badge"> <img src="https://img.shields.io/badge/Año-2026-green?style=for-the-badge"> </p>
🚀 1. Nombre del Proyecto
El impacto de las nuevas tecnologías en la sociedad: visualización del futuro

Aplicado a través del desarrollo del videojuego Atari Pong, programado en Python + Pygame, demostrando cómo la tecnología influye en la vida moderna y cómo la programación permite crear sistemas funcionales.

🧩 2. Descripción del Proyecto

Este proyecto forma parte del Proyecto Integrador de las 4 unidades de la asignatura.
El objetivo es analizar el impacto de las tecnologías actuales mediante la creación de un software interactivo.

Se desarrolló una versión propia del juego clásico Atari Pong, donde se aplican:

🟦 Estructuras de decisión

🔁 Ciclos repetitivos

🎮 Manejo de eventos

🧱 Estructuras de datos

🧠 Funciones y modularidad

🖥️ Programación estructurada

🎯 3. Propósito del Proyecto

Comprender cómo las tecnologías influyen en nuestra vida diaria mediante la creación de un software real.
Este proyecto conecta la teoría del curso con el desarrollo de un sistema completamente funcional.

🎓 4. Objetivos de Aprendizaje

✔ Implementar estructuras lógicas y repetitivas
✔ Usar funciones correctamente estructuradas
✔ Manejar eventos del usuario en tiempo real
✔ Aplicar modularidad en el código
✔ Integrar conocimientos de las 4 unidades
✔ Publicar un proyecto funcional en GitHub

🛠️ 5. Tecnologías Utilizadas
Tecnología	Descripción
🐍 Python 3.12	Lenguaje de programación
🎮 Pygame 2.6.1	Librería para videojuegos
💻 VSCode	Entorno de desarrollo
📊 Raptor	Diagramas de flujo
🔗 Git & GitHub	Control de versiones
📁 6. Estructura del Repositorio
pong-atari/
│
├── docs/
│   └── diagrams/        → Diagramas exportados desde Raptor
│
├── raptor/              → Archivos .rap originales
│
├── src/
│   └── python/
│         └── pong.py    → Código completo del juego
│
├── requirements.txt     → Dependencias del proyecto
└── README.md            → Este documento
⚙️ 7. Instalación y Ejecución
🔹 1. Crear entorno virtual
python -m venv venv
🔹 2. Activarlo (Windows)
venv\Scripts\activate
🔹 3. Instalar dependencias
pip install -r requirements.txt
🔹 4. Ejecutar el juego
python src/python/pong.py
🕹️ 8. Funcionalidades del Juego
🎮 Controles

Jugador 1 → W / S

Jugador 2 → ↑ / ↓

⚪ Dinámica del juego

Movimiento fluido de paletas

Movimiento automático de pelota

Rebotes contra paredes y paletas

Sistema de puntaje automático

Mensaje final del ganador

Reinicio aleatorio de la pelota después de cada punto

🧠 Loop Principal

Controla:
evento → movimiento → colisiones → puntaje → dibujo → refresco

✨ Gráficos simples y funcionales

Paletas blancas

Pelota

Fondo negro

Puntajes visibles en pantalla

🧠 9. Explicación del Código (resumen técnico)

El archivo pong.py contiene:

🔹 Configuración inicial

Pantalla, FPS, fuente, reloj.

🔹 Variables del juego

Posiciones, velocidades y puntajes.

🔹 Función reset_ball()

Reinicia pelota al centro + dirección aleatoria.

🔹 Función show_winner()

Muestra mensaje final en pantalla.

🔹 Loop while running:

Controla:

Eventos (cerrar ventana)

Movimiento de paletas

Movimiento de pelota

Colisiones

Sistema de puntajes

Condición de victoria

Dibujado de objetos

Actualización de pantalla

🔹 Finalización segura

pygame.quit() y sys.exit()

🎥 10. Video Demostrativo

📌 Agrega aquí tu enlace cuando lo subas a YouTube o Google Drive

📝 11. Conclusiones

El desarrollo del videojuego Pong permitió comprender:

🧠 El uso real de funciones

🔁 La importancia de ciclos repetitivos

⚙️ El flujo completo de un programa

🎮 Cómo se maneja la interacción en tiempo real

🚀 Cómo las nuevas tecnologías permiten crear software que impacta a la sociedad

Este proyecto integra completamente los contenidos de las 4 unidades del curso y demuestra la importancia de la programación en la construcción de tecnologías modernas.

✒️ 12. Autor

Oscar Caisatoa
Estudiante de Programación
Año 2026