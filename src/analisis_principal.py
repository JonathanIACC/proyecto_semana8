import pandas as pd
import numpy as np
from scipy import stats
import os
from funciones_analisis import (
    cargar_datos,
    calcular_metricas,
    analisis_por_planta,
    intervalo_confianza_eficiencia,
    evaluar_calidad_datos,
    exportar_reportes,
    guardar_resultados
)

def main():
    """
    Función principal que ejecuta el flujo completo de análisis
    """
    print("=" * 60)
    print(" PROYECTO AQUA LIMPIA S.A. - ANÁLISIS DE PLANTAS")
    print("=" * 60)
    
    # 1. Cargar datos
    print("\n Cargando datos...")
    ruta_datos = os.path.join('data', 'dataset_set_A_aguas_residuales.xlsx')
    df = cargar_datos(ruta_datos)
    print(f" Datos cargados: {len(df)} registros")
    print(f" Período: {df['fecha_registro'].min().date()} a {df['fecha_registro'].max().date()}")
    print(f" Plantas: {', '.join(df['planta'].unique())}")
    
    # 2. Calcular métricas
    print("\n  Calculando métricas...")
    df = calcular_metricas(df)
    print(f"  Eficiencia DBO calculada")
    print(f"   - Eficiencia promedio: {df['eficiencia_DBO_%'].mean():.2f}%")
    print(f"   - Eficiencia máxima: {df['eficiencia_DBO_%'].max():.2f}%")
    print(f"   - Eficiencia mínima: {df['eficiencia_DBO_%'].min():.2f}%")
    
    # 3. Evaluar calidad de datos
    print("\n  Evaluando calidad de datos...")
    calidad = evaluar_calidad_datos(df)
    print(f"  Evaluación completada:")
    print(f"   - Valores faltantes: {sum(calidad['valores_faltantes'].values())}")
    print(f"   - Registros duplicados: {calidad['registros_duplicados']}")
    print(f"   - Inconsistencias DBO (salida > entrada): {calidad['inconsistencia_DBO']}")
    
    # 4. Análisis por planta
    print("\n  Análisis por planta...")
    resumen = analisis_por_planta(df)
    print(resumen.to_string(index=False))
    
    # 5. Intervalos de confianza con SciPy
    print("\n  Calculando intervalos de confianza (95%)...")
    ic = intervalo_confianza_eficiencia(df)
    for planta, valores in ic.items():
        print(f"\n{planta}:")
        print(f"   - Media: {valores['media']:.2f}%")
        print(f"   - IC 95%: [{valores['ic_inferior']:.2f}%, {valores['ic_superior']:.2f}%]")
        print(f"   - n={valores['n_muestras']} muestras")
    
    # 6. Exportar reportes para diferentes áreas
    print("\n  Exportando reportes...")
    exportar_reportes(
        df,
        os.path.join('..', 'outputs', 'reporte_operaciones.xlsx'),
        os.path.join('..', 'outputs', 'reporte_gestion_ambiental.xlsx')
    )
    print("  Reporte Operaciones: outputs/reporte_operaciones.xlsx")
    print("  Reporte Gestión Ambiental: outputs/reporte_gestion_ambiental.xlsx")
    
    # 7. Guardar resultados con Joblib
    print("\n  Guardando resultados...")
    resultados = {
        'resumen_plantas': resumen,
        'intervalos_confianza': ic,
        'calidad_datos': calidad,
        'metricas_globales': {
            'eficiencia_promedio': float(df['eficiencia_DBO_%'].mean()),
            'tasa_cumplimiento': float(df['cumplimiento_norma'].mean()),
            'caudal_promedio': float(df['caudal_entrada_m3_d'].mean()),
            'energia_promedio': float(df['energia_aeracion_kWh'].mean())
        }
    }
    guardar_resultados(resultados, os.path.join('..', 'outputs', 'analisis_completo.joblib'))
    print("  Resultados guardados: outputs/analisis_completo.joblib")
    
    print("\n" + "=" * 60)
    print("  ANÁLISIS COMPLETADO EXITOSAMENTE")
    print("=" * 60)
    
    return df, resultados

if __name__ == "__main__":
    df, resultados = main()