
# Transporte Inteligente Bogotá

## Descripción

El sistema utiliza técnicas de procesamiento de lenguaje
natural para analizar opiniones ciudadanas relacionadas
con el transporte público de Bogotá y generar propuestas
de optimización.

## Objetivo

Desarrollar una solución basada en inteligencia artificial
que permita recolectar, procesar y analizar información
textual para identificar oportunidades de mejora en el
transporte público de Bogotá.

## Tecnologías utilizadas

- Python
- Selenium
- spaCy
- Pandas
- Matplotlib
- PyTest
- Hypothesis
- Visual Studio Code

## Funcionalidades

- Recolección automatizada de información.
- Almacenamiento de datos en archivos CSV.
- Limpieza y depuración de comentarios.
- Procesamiento de lenguaje natural.
- Reconocimiento de entidades.
- Clasificación de problemáticas.
- Generación de propuestas de optimización.
- Visualización de gráficos estadísticos.
- Validación mediante pruebas automatizadas.

## Estructura del proyecto

TransporteIA_Bogota/
- main.py
- recoleccion.py
- limpieza.py
- analisis.py
- propuestas.py
- graficas.py
- requirements.txt
- README.md
- datos/
- resultados/
- tests/
  - test_recoleccion.py
  - test_limpieza.py
  - test_analisis.py
  - test_propuestas.py

## Instalación

Crear un entorno virtual:

    python -m venv .venv

Activar el entorno virtual en Windows:

    .\.venv\Scripts\Activate.ps1

Instalar las dependencias:

    python -m pip install -r requirements.txt

Instalar el modelo de lenguaje en español:

    python -m spacy download es_core_news_sm

## Ejecución

    python main.py

## Pruebas automatizadas

    python -m pytest tests -v

## Resultados obtenidos

- Registros recolectados: 6.
- Comentarios depurados: 5.
- Registros descartados: 1.
- Categorías temáticas identificadas: 5.
- Propuestas generadas: 5.
- Gráficos estadísticos generados: 3.
- Pruebas automatizadas exitosas: 30.
- Pruebas fallidas: 0.
- Tiempo de validación integrada: 3,34 segundos.

## Fuente de información

Portal oficial de Bogotá. Foro de participación ciudadana
sobre la cultura en el uso de TransMilenio.

https://bogota.gov.co/yo-participo/foros/cultura-en-el-uso-de-transmilenio-en-bogota

## Limitaciones

La plataforma X solicitó autenticación, por lo cual se
utilizó una fuente alternativa de información pública.

La muestra corresponde a cinco opiniones históricas y
no representa la totalidad de los usuarios del transporte
público de Bogotá.

Las recomendaciones generadas son exploratorias y
requieren validación mediante datos operativos reales.

El éxito de las pruebas automatizadas no equivale a
la precisión del modelo de inteligencia artificial.

## Autor


NRC-70114-Inteligencia Artificial
2026
