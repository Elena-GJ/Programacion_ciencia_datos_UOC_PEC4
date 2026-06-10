"""
Ejercicio 6 - En primer lugar, se calcula el núumero total de goles 
marcados en casa, marcados como visitantes y goles totales; luego, otra
función calcula el total de goles marcados por cada equipo (jugando como
locales, visitantes o en total); y finalmente, la última función devuelve
un dataset con cada uno de estos cálculos realizados por equipo (puntos
totales, goles totales, goles marcados en casa y goles marcados fuera).

Autor: Elena Garrido Jiménez
"""

import pandas as pd

def fun_total_goals(data):
    """
    Función que devuelve el total de goles marcados en casa, como visitantes
    y en total.
    """
    # Devolvemos directamente los valores de la suma de los goles en casa, goles
    # del equipo visitante y la suma de goles totales
    return data['FTHG'].sum(), \
           data['FTAG'].sum(), \
           data['FTHG'].sum()+data['FTAG'].sum()

def fun_total_goals_by_team(data):
    """
    Devuelve el total de goles marcados por cada equipo, y el total de goles
    marcados como equipo local y visitante (por equipo) en 3 dataframes.
    """
    # Guardamos el total de goles de los equipos en casa
    home_goals_by_team = data.groupby('HomeTeam')['FTHG']\
                             .sum().reset_index(name='goals')
    # Guardamos el total de goles de los equipos visitantes
    away_goals_by_team = data.groupby('AwayTeam')['FTAG']\
                             .sum().reset_index(name='goals')
    # Renombramos las columnas para poder unirlo todo en un mismo dataset
    # (Pandas development team, s. f.-a)
    home_goals_by_team = home_goals_by_team.rename(columns={'HomeTeam':'Team'})
    away_goals_by_team = away_goals_by_team.rename(columns={'AwayTeam':'Team'})
    # Unimos los resultados en un mismo dataset (Pandas development team, s. f.-b)
    total_goals_by_team = pd.concat([home_goals_by_team, away_goals_by_team])
    # Sumamos todos los goles de todos los equipos
    total_goals_by_team = total_goals_by_team.groupby('Team').sum()
    # Devolvemos los resultados
    return home_goals_by_team, away_goals_by_team, total_goals_by_team

def fun_summary_1996_2025(total_points_by_team, home_goals_by_team, away_goals_by_team, total_goals_by_team):
    """
    Función que une en un solo dataframe los goles marcados por cada equipo (totales, 
    jugando como locales y jugando como visitantes) y los puntos obtenidos.
    """
    # Unimos todos los KPIs en base al equipo como clave (Pandas development team, s. f.-e)
    total_df = total_points_by_team.merge(home_goals_by_team, how='inner', on='Team')\
                                   .merge(away_goals_by_team, how='inner', on='Team', suffixes=('_home', '_away'))\
                                   .merge(total_goals_by_team, how='inner', on='Team')
    return total_df
