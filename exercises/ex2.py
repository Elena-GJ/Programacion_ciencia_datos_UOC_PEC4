"""
Ejercicio 2 - Creación de la función que calcula el número de partidos
jugados por equipo y lo representa gráficamente.

Autor: Elena Garrido Jiménez
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import config

def total_matches(data):
    """
    Esta función reúne los partidos jugados por los equipos locales y los visitantes,
    y agrupa ambos para saber el número total de partidos jugados por cada equipo
    independientemente de si jugaron en casa o fuera.
    Devuelve el total de partidos jugados por cada equipo.
    """
    # Cogemos los datos de los home team (Pandas Development Team, s.f.-a;
    # Pandas Development Team, s.f.-c)
    home_team = data.groupby(['HomeTeam']).size()\
                    .reset_index(name='matches_team_total')
    home_team = home_team.rename(columns={'HomeTeam':'Team'})

    # Cogemos los datos de los away team (Pandas Development Team, s.f.-a;
    # Pandas Development Team, s.f.-c)
    away_team = data.groupby(['AwayTeam']).size()\
                    .reset_index(name='matches_team_total')
    away_team = away_team.rename(columns={'AwayTeam':'Team'})

    # Los unimos juntos en un mismo dataset (Pandas Development Team, s.f.-b)
    df = pd.concat([home_team, away_team])

    # Devolvemos la suma de los partidos
    return df.groupby(['Team']).sum()\
             .reset_index()

def plot_matches_team_total(matches_team_total):
    """
    Esta función representa el número total de partidos jugados por cada equipo.
    Genera una gráfica en la carpeta /img.
    """
    # Crear la figura y los plots (The Matplotlib Development Team, s.f.-b)
    _, axes = plt.subplots(1, 1, figsize=(15, 15))
    # Distribución de goles marcados por los equipos de casa
    axes.bar(matches_team_total['Team'], matches_team_total['matches_team_total'])
    axes.set_title('Partidos jugados por cada equipo')
    axes.set_ylabel('Partidos jugados')
    # Ajustar el espacio entre los plots
    plt.tight_layout()
    # Mostrar los nombres para que se vean bien (Amit, 2025)
    plt.xticks(rotation=45)
    # Mostrar la figura
    # plt.show()
    # En el caso de la ejecución desde la versión de programa, guardamos los
    # resultados en la carpeta img (Bu, 2014)
    plt.savefig(os.path.join(os.path.dirname(__file__), '..', config.IMG_DIR, f'grafica_ex2_{config.nom_alumne}_{config.date_time}.png'))
