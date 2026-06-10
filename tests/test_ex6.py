"""
Test para comprobar el correcto funcionamiento de fun_total_goals
En este test vamos a comprobar los siguientes aspectos:
    - Los resultados (en forma de tupla) que devuelve la función
      son todos números positivos o iguales a 0
    - Los resultados (en forma de tupla) que devuelve la función
      son números enteros (no decimales)
    - Los goles totales (sum_total) son el resultado de sumar 
      los goles de los equipos locales y los visitantes 

Se devuelve un objeto booleano True si se cumplen las
condiciones previamente descritas, y False en otro caso.

Autor: Elena Garrido Jiménez
"""
import sys
import os
import unittest
import numpy as np
import pandas as pd

# Cargamos la función fun_total_goals de ../exercises/ex6.py (Python Software Foundation, 2001-a)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from exercises import ex6

# Leemos el archivo de datos
route = os.path.join(os.path.dirname(__file__), '..', 'data', 'LaLiga_Matches.csv')
df = pd.read_csv(route)

# Definimos la clase para testear fun_total_goals (Universitat Oberta de Catalunya, s.f.)
class TestFunTotalGoals(unittest.TestCase):
    """
    Definimos la clase para testear fun_total_goals (Universitat Oberta de Catalunya, s.f.),
    comprobando los siguientes puntos:
    - Los resultados (en forma de tupla) que devuelve la función
      son todos números positivos o iguales a 0
    - Los resultados (en forma de tupla) que devuelve la función
      son números enteros (no decimales)
    - Los goles totales (sum_total) son el resultado de sumar 
      los goles de los equipos locales y los visitantes 

    Se devuelve un objeto booleano True si se cumplen las condiciones previamente descritas,
    y False en otro caso.
    """
    # Esta función detecta si los valores son positivos o 0
    def test_valores_positivos(self):
        """Comprobamos que los valores son positivos iguales o mayores a 0"""
        result = ex6.fun_total_goals(df)
        for number in result:
            self.assertGreaterEqual(number, 0)

    # Esta función comprueba si los valores son números enteros, no decimales
    def test_valores_enteros(self):
        "Comprobamos que los valores son valores enteros, no decimales"
        result = ex6.fun_total_goals(df)
        for number in result:
            self.assertTrue(isinstance(number, (int, np.integer)))

    # Esta función detecta si los goles totales es la suma de los goles
    # marcados por equipos locales y visitantes
    def test_suma_correcta(self):
        "Comprobamos que goles totales es la suma de goles locales y visitantes"
        result = ex6.fun_total_goals(df)
        self.assertEqual(result[0] + result[1], result[2])

if __name__ == '__main__':
    unittest.main()
