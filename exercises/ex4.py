"""
Ejercicio 4 - Creación de una función que devuelve el total de 
partidos ganados por los equipos locales, visitantes y los que
terminan en empate. Luego, genera la gráfica correspondiente.

Autor: Elena Garrido Jiménez
"""
import os
import matplotlib.pyplot as plt
import config

# Devolvemos el total de partidos ganados por el equipo local
# (H de home), ganados por el visitante (A de away) y empatados
# (D de draw)
def FTR(data):
    """
    Esta función devuelve el total de partidos ganados por:
    - Equipo local (H)
    - Equipo visitante (A)
    - Empate (D)
    """
    # Devolvemos el número de partidos (Pandas Development Team, s.f.-c)
    return data.groupby(['FTR']).size().reset_index(name='ftr')

def plot_FTR(ftr):
    """
    Esta función representa gráficamente el número de partidos ganados 
    por el equipo local y el visitante, y guarda el resultado en ./img
    """
    # Crear la figura y los plots (The Matplotlib Development Team, s.f.-b)
    _, axes = plt.subplots(1, 1, figsize=(10, 10))
    # Distribución de goles marcados por los equipos de casa
    axes.bar(ftr['FTR'], ftr['ftr'])
    axes.set_title('Partidos ganados en casa/fuera')
    axes.set_ylabel('Partidos')
    # Ajustar el espacio entre los plots
    plt.tight_layout()
    # Mostrar la figura
    # plt.show()
    # Guardar la figura en la carpeta img (Bu, 2014)
    plt.savefig(os.path.join(os.path.dirname(__file__), '..', config.IMG_DIR, f'grafica_ex3_{config.nom_alumne}_{config.date_time}.png'))
