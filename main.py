"""
Módulo principal - Ejecución de todos los módulos y funcionalidades.

Autor: Elena Garrido Jiménez
"""
import os
import argparse
from exercises import ex1, ex2, ex3, ex4, ex5, ex6, ex7

# Definimos main.py
def main():
    """
    Función que contiene todo el código principal del programa. Se recibe el número de 
    ejercicio hasta el que se desea ejecutar el programa como parámetro, y en caso de
    no recibirlo o recibir un número que no esté comprendido entre 1 y 7, se devuelve
    un mensaje de ayuda.
    """
    # Definimos el parseado para todo el código (Mbambo, 2001)
    parser = argparse.ArgumentParser(description='Análisis de partidos de LaLiga')

    # Añadimos la variable ex para indicar hasta dónde debemos ejecutar
    # y el mensaje de ayuda (Mbambo, 2001)
    parser.add_argument('-ex', type=int, choices=range(1, 8),
                        metavar='N',
                        help='Ejecutar hasta el ejercicio número (solo admitido del 1 al 7): ')
    args = parser.parse_args()

    # Si no se proporciona número, o no está en el rango adecuado,
    # entonces imprimir la ayuda (Mbambo, 2001)
    if args.ex is None or args.ex > 7 or args.ex <= 0:
        parser.print_help()
        return

    # Definimos la variable de la ruta (Bu, 2014)
    route = os.path.join(os.path.dirname(__file__), 'data', 'LaLiga_Matches.csv')

    # Resultados ejercicio 1
    if args.ex >= 1:
        print('Resultados ejercicio 1: ')
        df = ex1.load_and_eda(route)
        # Solo generar imagen si es para ese ejercicio, si no, se generan de
        # forma incremental
        if args.ex == 1:
            ex1.plot_home_away_goals(df)
        print('\r\n')

    # Resultados ejercicio 2
    if args.ex >= 2:
        print('Resultados ejercicio 2: ')
        total_matches_per_team = ex2.total_matches(df)
        # Mostramos solo las 10 primeras filas
        print(total_matches_per_team.head(10))
        # Calculamos el valor de máximos partidos jugados y vemos
        # qué equipos cumplen esa condición
        max_matches = total_matches_per_team['matches_team_total'].max()
        print(total_matches_per_team[total_matches_per_team['matches_team_total'] == max_matches])
        # Generamos la gráfica con los partidos jugados por cada
        # equipo
        # Solo generar imagen si es para ese ejercicio, si no, se generan de
        # forma incremental
        if args.ex == 2:
            ex2.plot_matches_team_total(total_matches_per_team)
        print('\r\n')

    # Resultados ejercicio 3
    if args.ex >= 3:
        print('Resultados ejercicio 3: ')
        distr_goals_home = ex3.goals_distribution(df)[0]
        distr_goals_away = ex3.goals_distribution(df)[1]
        print(distr_goals_home)
        print(distr_goals_away)
        # Solo generar imagen si es para ese ejercicio, si no, se generan de
        # forma incremental
        if args.ex == 3:
            ex3.plot_goals_ditribution(distr_goals_home, distr_goals_away)
        print('\r\n')

    # Resultados ejercicio 4
    if args.ex >= 4:
        print('Resultados ejercicio 4: ')
        aux = ex4.FTR(df)
        aux['ftr_%'] = aux['ftr'] / aux['ftr'].sum() * 100
        print(aux)
        print('% de los partidos ganados por equipos locales: {}%'.format(
        round(aux.loc[aux['FTR'] == 'H', 'ftr_%'].values[0], 2)))
        # Solo generar imagen si es para ese ejercicio, si no, se generan de
        # forma incremental
        if args.ex == 4:
            ex4.plot_FTR(aux)
        print('\r\n')

    # Resultados ejercicio 5
    if args.ex >= 5:
        print('Resultados ejercicio 5: ')
        print(ex5.add_points(df).head(10))
        print(ex5.fun_total_points(df))
        print('El mejor equipo de todas las ligas es: {}'\
              .format(ex5.alltime_winner(ex5.fun_total_points(df)[1])))
        print('\r\n')

    # Resultados ejercicio 6
    if args.ex >= 6:
        print('Resultados ejercicio 6: ')
        print(ex6.fun_total_goals(df))
        df_total_points_by_team = ex5.fun_total_points(df)[1]
        home_goals_by_team, away_goals_by_team, total_goals_by_team = ex6.fun_total_goals_by_team(df)
        print(ex6.fun_summary_1996_2025(df_total_points_by_team, home_goals_by_team, away_goals_by_team, total_goals_by_team).head(10))
        print('\r\n')

    # Resultados ejercicio 7
    # No muestra ningún resultado en pantalla
    if args.ex >= 7:
        ex7.graf(df, list(df_total_points_by_team.sort_values(by='points', ascending=False).head().index))

if __name__ == '__main__':
    main()
