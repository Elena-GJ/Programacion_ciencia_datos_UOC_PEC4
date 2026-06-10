"""
Ejercicio 3 - Crea la función que devuelve el número de partido en base
a los goles marcados por el equipo local y visitante, y genera
posteriormente la gráfica correspondiente.

Autor: Elena Garrido Jiménez
"""
import os
import matplotlib.pyplot as plt
import config

def goals_distribution(data):
    """
    Esta función devuelve el número de partidos en función de los goles marcados
    por los equipos locales y los visitantes en dos datasets diferentes.
    """
    # Cogemos los datos de los home team (Pandas Development Team, s.f.-a)
    home_team = data.groupby(['FTHG']).size().reset_index(name='distr_goals_home')
    home_team = home_team.rename(columns={'FTHG':'goals'})
    # Cogemos los datos de los equipos visitantes (Pandas Development Team, s.f.-a)
    away_team = data.groupby(['FTAG']).size().reset_index(name='distr_goals_away')
    away_team = away_team.rename(columns={'FTAG':'goals'})
    # Devolvemos ambos datasets
    return home_team, away_team

def plot_goals_ditribution(distr_goals_home, distr_goals_away):
    """
    Representa gráficamente el número de partidos en función de los goles marcados
    por los equipos locales y visitantes, y crea una gráfica que se guarda en la 
    carpeta ./img
    """
    # Gráfica (The Matplotlib Development Team, s.f.-b)
    # Tamaño de la figura
    plt.figure(figsize=(5, 5))

    # Primera línea del plot: goles de equipos de casa
    plt.plot(distr_goals_home['goals'], distr_goals_home['distr_goals_home'],
             color='blue',
             label='Goles equipos locales (casa)',
             linewidth=2, marker='o')

    # Segunda línea del plot: goles de equipos visitantes
    plt.plot(distr_goals_away['goals'], distr_goals_away['distr_goals_away'],
             color='red',
             label='Goles equipos visitantes',
             linewidth=2, marker='o')

    # Renombramos ejes, título y ponemos leyenda
    plt.title('Distribución de goles marcados por los equipos locales y visitantes')
    plt.xlabel('Goles')
    plt.ylabel('Partidos')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    # Mostramos el gráfico generado
    # plt.show()
    # Guardamos el gráfico generado en la carpeta correspondiente (Bu, 2014)
    plt.savefig(os.path.join(os.path.dirname(__file__), '..', config.IMG_DIR, f'grafica_ex3_{config.nom_alumne}_{config.date_time}.png'))
