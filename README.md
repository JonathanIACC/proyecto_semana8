# 🌊 Proyecto Analítico AquaLimpia S.A.
## Objetivo
Evaluar el desempeño operativo y ambiental de tres plantas de tratamiento de aguas residuales, identificando patrones de eficiencia, cumplimiento normativo y consumo de recursos, para apoyar decisiones correctivas y reportes regulatorios.

## Datos
- Archivo: `dataset_set_A_aguas_residuales.xlsx`
- Período: Julio a Octubre 2025
- Variables clave: caudal, DBO entrada/salida, energía, lodos, cumplimiento normativo (0/1)

## Metodología
1. Carga y estandarización de fechas
2. Cálculo de eficiencia de remoción de DBO
3. Agregación por planta y cálculo de intervalos de confianza (95%) con SciPy
4. Evaluación de calidad de datos (faltantes, duplicados, consistencia lógica)
5. Exportación de reportes por área y generación de dashboard interactivo

## Resultados Principales
- La eficiencia promedio varía entre plantas, con intervalos de confianza que permiten comparar estabilidad operativa.
- El cumplimiento normativo se correlaciona con picos de caudal y consumo energético.
- Se detectaron registros donde DBO_salida > DBO_entrada, lo que sugiere errores de medición o condiciones operativas atípicas.

## Reflexión Ética
El análisis de datos ambientales conlleva responsabilidad profesional. Presentar solo indicadores favorables podría ocultar riesgos regulatorios. Se recomienda:
- Comunicar tanto hallazgos como limitaciones
- No manipular umbrales de cumplimiento
- Proteger la trazabilidad de los datos para auditorías externas

## Cómo ejecutar
```bash
pip install -r requirements.txt
python src/analisis_principal.py
streamlit run src/dashboard_app.py