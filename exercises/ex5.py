"""
Ejercicio 5 - Se crean columnas para calcular el número de puntos 
para los equipos locales y visitantes en cada partido, luego otra
función calcula el número de puntos totales obtenidos por cada 
equipo a lo largo de todas las temporadas, y finalmente otra
función calcula el equipo que más puntos ha generado en todas las
temporadas.

Autor: Elena Garrido Jiménez
"""

import pandas as pd

def add_points(data):
    """
    Esta función añade dos nuevas columnas al dataframe, que calcula
    los puntos obtenidos por los equipos locales y visitantes. La regla
    es sencilla: si gana, se otorgan 3 puntos, si pierden 0 puntos, y
    1 punto si empatan.
    Luego, se devuelve el dataframe con estas dos columnas añadidas.
    """
    # Si gana el equipo recibe 3 puntos, si pierde, 0 y si empata, 1.
    # Usamos una función lambda para asignar los puntos (GeeksforGeeks, 2025)
    data['points_home'] = data['FTR'].apply(lambda x: 3 if x == 'H' else
                                                     (1 if x == 'D' else 0))
    data['points_away'] = data['FTR'].apply(lambda x: 3 if x == 'A' else
                                                     (1 if x == 'D' else 0))
    return data

def fun_total_points(data):
    """
    Función que calcula el total de puntos obtenidos por cada equipo
    en todas las temporadas, contando los puntos obtenidos como equipo
    local y visitante. Devuelve un dataframe y una serie con estos
    puntos.
    """
    # Calculamos los puntos de los locales y de los visitantes
    points_home = data.groupby('HomeTeam')['points_home'].sum()\
                      .reset_index(name='points')
    points_away = data.groupby('AwayTeam')['points_away'].sum()\
                      .reset_index(name='points')
    # Agrupamos por equipo para contar el total de puntos
    # (Pandas development team, s.f.-a)
    points_home = points_home.rename(columns={'HomeTeam':'Team'})
    points_away = points_away.rename(columns={'AwayTeam':'Team'})
    # Unimos los dos datasets (Pandas development team, s. f.-b)
    points = pd.concat([points_home, points_away])
    # Volvemos a calcular la suma de puntos
    points = points.groupby('Team').sum()
    # Extraemos la serie de puntos
    series = points['points']
    # Devolvemos tanto series como dataframe
    return series, points

def alltime_winner(df_total_points):
    """
    Devuelve el equipo que más puntos ha obtenido en todas las
    temporadas registradas.
    """
    # Devolvemos el índice (equipo) del valor máximo de los puntos
    # (Pandas development team. s. f.-d)
    return df_total_points['points'].idxmax()
