"""
Ejercicio 7 - Genera un grafo donde se indica el número de partidos
jugados entre sí por los equipos seleccionados a lo largo de todas
las temporadas.

Autor: Elena Garrido Jiménez
"""

import os
import networkx
import matplotlib.pyplot as plt
import config

def graf(data, selected_teams):
    """
    Función que, en base al dataset y equipos proporcionados, realiza un grafo
    donde se representan el número de partidos jugados históricamente entre
    dichos equipos.
    Se genera una imagen, guardada en la carpeta ./img
    """
    # En primer lugar, seleccionamos solo quellas celdas donde el equipo de casa
    # y el equipo visitante estén contenidas en selected_teams
    data = data[(data['HomeTeam'].isin(selected_teams)) &
                (data['AwayTeam'].isin(selected_teams))]

    # En segundo lugar, tenemos que hacer el cruce de todos los posibles partidos
    # Entre los equipos, sin importar si es local o visitante
    # (Pandas development team, s. f.-c)
    data = data.groupby(['HomeTeam', 'AwayTeam']).size().reset_index(name='matches')

    # Creamos una columna adicional que nos diga los equipos que se enfrentaron
    # entre sí por orden alfabético (GeeksforGeeks, 2025)
    data['teams'] = data[['HomeTeam', 'AwayTeam']].apply(lambda x: x['HomeTeam'] + '-' + x['AwayTeam']
                                                         if str(x['HomeTeam']) < str(x['AwayTeam'])
                                                         else x['AwayTeam'] + '-' + x['HomeTeam'], axis=1)
    # Agrupamos el total de los partidos y los sumamos
    data = data.groupby('teams')[['matches']].sum().reset_index()
    # Recuperamos las columnas originales de los equipos
    # (Pandas development team, s. f.-f)
    data[['HomeTeam', 'AwayTeam']] = data['teams'].str.split('-', expand=True)
    # Borramos la columna auxiliar
    data = data.drop(columns=['teams'])
    # display(data)

    # Creamos la gráfica (NetworkX developers, 2026)
    G = networkx.Graph()
    # Añadimos los nodos (NetworkX developers, 2026)
    G.add_nodes_from(selected_teams)
    # Añadimos las aristas (NetworkX developers, 2026)
    for _, row in data.iterrows():
        G.add_edge(row['HomeTeam'], row['AwayTeam'], weight=row['matches'])
    # Añadimos los pesos en las aristas (NetworkX developers, 2026)
    for edge in G.edges(data=True):
        G[edge[0]][edge[1]]['weight'] = edge[2]['weight']

    # Mostramos la gráfica con sus pesos (NetworkX developers, 2026)
    networkx.draw(G, with_labels=True, font_weight='bold')
    edge_labels = networkx.get_edge_attributes(G, 'weight')
    networkx.draw_networkx_edge_labels(G, pos=networkx.spring_layout(G), edge_labels=edge_labels)
    # plt.show()
    # Generamos la gráfica correspondiente (Bu, 2014)
    plt.savefig(os.path.join(os.path.dirname(__file__), '..', config.IMG_DIR, f'grafica_ex3_{config.nom_alumne}_{config.date_time}.png'))
