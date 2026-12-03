# Investigación UNT en cifras — Inteligencia científica

Prototipo de la Unidad de Estadística. Panel de indicadores, RENACYT, proyectos, laboratorios, mapa temático (TF-IDF + NMF), coincidencias de colaboración y comparador por facultad. Visualizaciones Plotly integradas en una interfaz HTML/CSS personalizada. Navegación, filtros, fichas y CSV funcionan localmente en el navegador. No requiere claves de API ni conexión para mostrar gráficos.

## Opción A: GitHub Pages (recomendada por simplicidad)
1. Descomprimir el ZIP. Subir `index.html` al directorio raíz de `dashboard-investigacion-unt` (no al repositorio de satisfacción).
2. Commit changes. Settings > Pages > Deploy from a branch > main > / (root) > Save.
3. Abrir la dirección publicada. También puede abrirse `index.html` directamente desde una carpeta local.

## Opción B: Streamlit Community Cloud
1. Subir el contenido del ZIP al repositorio: `app.py`, `index.html`, `requirements.txt`, `.streamlit/config.toml`, `data/` y este README. El directorio `.streamlit` puede estar oculto en algunos exploradores; es opcional.
2. En share.streamlit.io crear una app desde el repositorio, rama main, Main file path `app.py`. Deploy.
3. Para ejecución local: `pip install -r requirements.txt` y `streamlit run app.py`.

La app Streamlit envuelve el panel interactivo en un componente HTML. La interfaz HTML se probó en Chromium, escritorio y móvil; el servidor Streamlit no se pudo ejecutar en el entorno de generación (dependencia no disponible). Los archivos CSV/JSON en data/ documentan los resultados analíticos; las tablas y resultados están incorporados en index.html para publicar sin dependencias. Cambiar solo un CSV no actualiza automáticamente la interfaz; se debe regenerar el HTML y el análisis temático con los nuevos datos. No se incluye un proceso automático de actualización.

## Control de datos
- 2021: 306; 2022: 328; 2023: 319; 2024: 328; 2025: 308; 2026: 302 proyectos. Los 8182 registros de participación se conciliaron por archivo y primera fila; no se suman como proyectos. El conteo no deduplica entre años.
- RENACYT: 340 al 10/11/2026; la nota del Excel advierte discrepancia en la fuente original por condición laboral. Se conserva el detalle proporcionado.
- Laboratorios: 84 en 8 facultades, sin fecha; los datos faltantes no son ceros.
- No se recibió padrón independiente de docentes investigadores UNT.
- Mapa temático: 12 grupos NMF exploratorios sobre títulos, con umbral relativo del 35% y 171 títulos sin asignación dominante en 2021–2026. Etiquetas sugeridas, no categorías oficiales. Similaridad combinada de TF-IDF y perfil temático.
- Redes: coincidencias agregadas de nombres normalizados; no se presume identificación ni afiliación confirmada. Sin nombres ni identificadores personales de integrantes en el paquete.
- Validar y autorizar institucionalmente la difusión de los archivos, incluyendo los títulos y enlaces de origen, antes de usar un repositorio público.
