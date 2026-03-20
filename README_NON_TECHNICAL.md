# Predicciones de Empleo (Skill Demand Predictor) 🌟

¡Bienvenido! Este programa ayuda a saber qué habilidades pedirán más las empresas en el futuro, analizando las ofertas de trabajo actuales.

## 🧐 ¿Para qué sirve?
Imagínate que quieres saber si aprender **Python** o **Excel** será más importante el próximo año. Este programa:
1. Lee miles de ofertas de trabajo.
2. Identifica qué habilidades se piden.
3. Te dice, mediante gráficas, cuáles están subiendo y cuáles están bajando.

## 🚀 ¿Cómo se usa? (Guía rápida)

### 1. Preparación (Solo la primera vez)
- Asegúrate de tener instalado **Python** en tu computadora.
- Abre una ventana de comandos (PowerShell o Terminal) en la carpeta del proyecto.
- Escribe esto y presiona Enter:
  ```bash
  python -m venv venv
  .\venv\Scripts\activate
  pip install -e .
  ```

### 2. Ver los resultados (El Panel de Control)
Para ver las gráficas y las predicciones de forma fácil, escribe esto:
```bash
streamlit run src/adapters/inbound/dashboard/app.py
```
Se abrirá una página en tu navegador donde podrás ver todo de forma visual e interactiva.

## 📊 ¿Qué verás en el programa?
- **Habilidades de moda**: Las que más están pidiendo ahora mismo.
- **Predicciones a futuro**: Una estimación de cuántas veces se pedirá esa habilidad en los próximos meses.
- **Habilidades emergentes**: Esas tecnologías nuevas que están empezando a sonar fuerte.

## 🛠️ Preguntas Frecuentes
- **¿Necesito saber programar para usarlo?**
  No para ver los resultados. Una vez que el programa está instalado, solo necesitas escribir el comando para abrir el panel visual.
- **¿De dónde saca la información?**
  Analiza textos de vacantes de empleo usando inteligencia artificial para "leer" y entender lo que piden las empresas.

---
*Hecho para ayudarte a tomar mejores decisiones en tu carrera profesional.*
