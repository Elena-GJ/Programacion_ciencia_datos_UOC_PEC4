"""
Ejercicio 1 - Carga y análisis exploratorio del dataset de LaLiga.
Generación de la figura donde se muestra el número de partidos en base
a los goles marcados por el equipo local y visitante.

Autor: Elena Garrido Jiménez
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import config

def load_and_eda (file):
    """
    Carga el dataset, borra las columnas HTHG, HTAG y HTR.

    Finalmente, se muestran los primeros y últimos 5 resultados, 
    y los valores estadísticos descriptivos de las columnas numéricas restantes.

    Por último, devolvemos el dataset.
    """
    # Carga del dataset
    df = pd.read_csv(file)
    # Borrado de columnas
    df = df.drop(columns=['HTHG', 'HTAG', 'HTR'])
    # Muestra los primeros valores y los últimos
    print(df.head())
    print(df.tail())
    # Mostramos los valores estadísticos del dataset
    print(df.describe())
    # Devolvemos el dataset
    return df

def plot_home_away_goals(data):
    """
    Crea la figura donde se muestran el número de partidos en función de los goles
    marcados por el equipo local y el visitante. Esta figura se guarda en ./img.
    """
    # Crear la figura y los dos plots (The Matplotlib Development Team, s.f.-a)
    fig, axes = plt.subplots(1, 2, figsize=(10, 10))
    fig.suptitle('Distribución de goles marcados por los equipos de casa y de fuera')
    # Distribución de goles en box plot marcados por los equipos de casa
    axes[0].boxplot(data['FTHG'])
    axes[0].set_title('Distribución de goles marcados por los equipos de casa')
    axes[0].set_ylabel('Goles')
    # Distribución de goles marcados por los equipos de fuera
    axes[1].boxplot(data['FTAG'])
    axes[1].set_title('Distribución de goles marcados por los equipos de fuera')
    axes[1].set_ylabel('Goles')
    # Ajustar el espacio entre los plots
    plt.tight_layout()
    # Mostrar la figura
    # plt.show()
    # Para el código en src, en vez de mostrar la figura, la guardaremos en la carpeta img (Bu, 2014)
    plt.savefig(os.path.join(os.path.dirname(__file__), '..', config.IMG_DIR, f'grafica_ex1_{config.nom_alumne}_{config.date_time}.png'))
