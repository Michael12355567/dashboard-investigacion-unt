# Investigación UNT en cifras

Aplicativo de consulta estadística institucional.

## Publicación
Reemplazar `index.html` y `app.py` en la raíz del repositorio existente. Streamlit ejecuta `app.py` (rama `main`). Los datos se encuentran incorporados en el HTML, y la carpeta `data` contiene los archivos procesados para revisión. Las descargas son archivos Excel `.xlsx` con encabezados y filtros.

## Datos
- RENACYT: corte 10/11/2026.
- Docentes investigadores UNT: cuadro proporcionado, periodos 2023-I, 2024-II, 2025-I y 2026-I (162, 146, 168 y 174).
- Proyectos: DIN, registros 2021–2026. Una fila por proyecto registrado en cada año, sin duplicar por integrante.
- Laboratorios: 84 registros agregados en ocho facultades. No se asumen ceros para facultades que no figuran en la fuente.
- Temas sugeridos: análisis exploratorio TF-IDF + NMF de títulos, 12 componentes; asignación con peso relativo ≥35%; los restantes quedan en temas diversos. Las etiquetas son orientativas y no equivalen a líneas oficiales. Se conservan las sugerencias de proyectos relacionados de la versión anterior.

Los totales de RENACYT y docentes investigadores UNT corresponden a indicadores distintos y no se deben sumar. Los datos deben contar con autorización institucional para difusión.

## Perfil por facultad
Sustituye el comparador. Permite seleccionar una facultad y el año de proyectos; muestra los cuatro indicadores con sus respectivos periodos, las series históricas disponibles y la descarga de una ficha Excel integrada. No establece rankings ni suma indicadores distintos.
