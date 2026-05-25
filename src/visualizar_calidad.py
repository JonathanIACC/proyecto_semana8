import pandas as pd
import matplotlib
matplotlib.use('TkAgg')  # Backend interactivo
import matplotlib.pyplot as plt
import os

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ruta_datos = os.path.join(script_dir, '..', 'data', 'dataset_set_A_aguas_residuales.xlsx')
    ruta_salida = os.path.join(script_dir, '..', 'outputs', 'calidad_datos.png')
    
    df = pd.read_excel(ruta_datos)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Boxplot DBO entrada por planta
    axes[0].boxplot([
        df[df['planta']=='Planta Norte']['DBO_entrada_mg_L'],
        df[df['planta']=='Planta Centro']['DBO_entrada_mg_L'],
        df[df['planta']=='Planta Sur']['DBO_entrada_mg_L']
    ], tick_labels=['Norte', 'Centro', 'Sur'])
    axes[0].set_title('DBO Entrada por Planta (valores atípicos)')
    axes[0].set_ylabel('mg/L')

    # Scatter DBO salida vs entrada
    axes[1].scatter(df['DBO_entrada_mg_L'], df['DBO_salida_mg_L'], alpha=0.5)
    axes[1].plot([0, 500], [0, 500], 'r--', label='Línea ideal')
    axes[1].set_xlabel('DBO Entrada')
    axes[1].set_ylabel('DBO Salida')
    axes[1].set_title('Relación DBO Entrada vs Salida')
    axes[1].legend()

    plt.tight_layout()
    
    plt.savefig(ruta_salida, dpi=300)
    print(f" Gráfico guardado en: {ruta_salida}")
    plt.show()