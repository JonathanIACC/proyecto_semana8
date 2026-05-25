import pandas as pd
import numpy as np
from scipy import stats
import joblib
import os

import pandas as pd
import numpy as np
from scipy import stats
import joblib
import os

def cargar_datos(ruta_archivo: str) -> pd.DataFrame:
    dir_actual = os.path.dirname(os.path.abspath(__file__))
    ruta_absoluta = os.path.join(dir_actual, '..', ruta_archivo)
    
    df = pd.read_excel(ruta_absoluta)
    df['fecha_registro'] = pd.to_datetime(df['fecha_registro'])
    return df

def calcular_metricas(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['eficiencia_DBO_%'] = np.where(
        df['DBO_entrada_mg_L'] > 0,
        ((df['DBO_entrada_mg_L'] - df['DBO_salida_mg_L']) / df['DBO_entrada_mg_L']) * 100,
        np.nan
    )
    df['cumplimiento_norma'] = pd.to_numeric(df['cumplimiento_norma'], errors='coerce').fillna(0).astype(int)
    return df

def analisis_por_planta(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby('planta').agg(
        dias_operados=('fecha_registro', 'count'),
        caudal_promedio=('caudal_entrada_m3_d', 'mean'),
        DBO_entrada_promedio=('DBO_entrada_mg_L', 'mean'),
        DBO_salida_promedio=('DBO_salida_mg_L', 'mean'),
        eficiencia_promedio=('eficiencia_DBO_%', 'mean'),
        energia_promedio=('energia_aeracion_kWh', 'mean'),
        lodos_promedio=('lodos_generados_kg_d', 'mean'),
        tasa_cumplimiento=('cumplimiento_norma', 'mean')
    ).reset_index()

def intervalo_confianza_eficiencia(df: pd.DataFrame, confianza: float = 0.95) -> dict:
    ic_resultados = {}
    for planta, grupo in df.groupby('planta'):
        datos = grupo['eficiencia_DBO_%'].dropna()
        n = len(datos)
        if n < 2:
            continue
        media = np.mean(datos)
        sem = stats.sem(datos)  # Error estándar de la media
        limites = stats.t.interval(confianza, df=n-1, loc=media, scale=sem)
        ic_resultados[planta] = {
            'media': round(media, 2),
            'ic_inferior': round(limites[0], 2),
            'ic_superior': round(limites[1], 2),
            'n_muestras': n
        }
    return ic_resultados

def evaluar_calidad_datos(df: pd.DataFrame) -> dict:
    """
    Diagnóstico automático de calidad de datos.
    Identifica faltantes, duplicados, inconsistencias lógicas y rangos inválidos.
    """
    return {
        'total_registros': len(df),
        'valores_faltantes': df.isnull().sum().to_dict(),
        'registros_duplicados': int(df.duplicated().sum()),
        'rango_fechas': f"{df['fecha_registro'].min().strftime('%Y-%m-%d')} a {df['fecha_registro'].max().strftime('%Y-%m-%d')}",
        'plantas_detectadas': df['planta'].unique().tolist(),
        'inconsistencia_DBO': int((df['DBO_salida_mg_L'] > df['DBO_entrada_mg_L']).sum()),
        'cumplimiento_fuera_rango': int((~df['cumplimiento_norma'].isin([0, 1])).sum())
    }

def exportar_reportes(df: pd.DataFrame, ruta_ops: str, ruta_amb: str) -> None:
    """
    Genera archivos Excel diferenciados según lo solicitado en la tarea:
    - Operaciones: caudal, DBO entrada/salida, energía, lodos, eficiencia.
    - Gestión Ambiental: DBO salida, cumplimiento normativo, eficiencia.
    """
    os.makedirs(os.path.dirname(ruta_ops), exist_ok=True)
    
    cols_ops = ['fecha_registro', 'planta', 'caudal_entrada_m3_d', 'DBO_entrada_mg_L',
                'DBO_salida_mg_L', 'energia_aeracion_kWh', 'lodos_generados_kg_d', 'eficiencia_DBO_%']
    cols_amb = ['fecha_registro', 'planta', 'DBO_salida_mg_L', 'cumplimiento_norma', 'eficiencia_DBO_%']
    
    df[cols_ops].to_excel(ruta_ops, index=False)
    df[cols_amb].to_excel(ruta_amb, index=False)

def guardar_resultados(objeto, ruta: str) -> None:
    """Persiste objetos (DataFrames, diccionarios, modelos) usando Joblib."""
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    joblib.dump(objeto, ruta)

def cargar_resultados(ruta: str):
    """Carga artefactos guardados previamente con Joblib."""
    return joblib.load(ruta)