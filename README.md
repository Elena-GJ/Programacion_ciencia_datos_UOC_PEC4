## Nombre de la alumna: Elena Garrido Jiménez.
**Nota importante**: a la hora de ejecutar el código, mi usuario de mi propio ordenador personal es garji (de mi correo electrónico personal), de forma que todas las capturas de las consolas de comando son con este usuario.

## Estructura y organización de las carpetas del proyecto:
- src/: carpeta principal.
   - main.py: fichero principalque contiene los ejercicios de la PEC.
   - __init__.py
   - exercises/: contiene las funciones de los diferentes ejercicios.
     - __init__.py
     - ex1.py, ex2.py... ex7.py
   - data/: el dataset.
   - img/: imágenes generadas a través del código.
   - tests/:
     - __init__.py
     - tests_ex6.py: sólo se te pedirá test sobre el ejercicio 6.
- doc/: documentación generada.
- screenshots/: contiene las capturas de pantalla requeridas para esta práctica.
- requirements.txt: librerías necesarias.
- README.md (este documento): Información sobre el proyecto, cómo ejecutarlo, cómo comprobar el linting,
generar la documentación y ejecutar los tests.
- LICENSE: fichero de licencia.

De acuerdo con Python SOftware Foundation (2001-b), los diferentes ficheros __init__.py son importantes de cara a que un directorio se reconozca como paquete. Sin él, Python no sabe que esa carpeta contiene módulos importables.

## Instalación del proyecto a partir de requirements.txt, en un entorno venv limpio.
Para instalar el proyecto en un entorno virtual limpio, primero se ha de seleccionar el entorno en el que se desea instalar el proyecto (llamémosle, por ejemplo, envtest), y luego, se ha de activar el mismo. Finalmente, instalamos el proyecto (Corso, 2020):

```bash
python -m envtest
envtest\Scripts\activate
pip install -r requirements.txt
```

## Ejecución del proyecto
Los resultados de la ejecución del proyecto se pueden ver tanto en las gráficas de la carpeta ./img como en las capturas de pantalla contenidas en la carpeta ./screenshots, donde ya hemos advertido al inicio del documento que mi usuario personal en mi ordenador es garji (de mi correo electrónico personal).

## Comprobación del análisis estático (linting)
Para analizar la calidad del código con pylint, hemos usado la siguiente línea de código (stenhault, 2014):

```bash
pylint --rcfile=.pylintrc src/
```

La configuración personalizada se encuentra en el archivo `.pylintrc`, donde se han modificado las siguientes líneas dentro de la variable "disable" para poder deshabilitar los siguientes mensajes:
disable=raw-checker-failed,
        bad-inline-option,
        locally-disabled,
        file-ignored,
        suppressed-message,
        useless-suppression,
        deprecated-pragma,
        use-symbolic-message-instead,
        use-implicit-booleaness-not-comparison-to-string,
        use-implicit-booleaness-not-comparison-to-zero,
        invalid-name,
        line-too-long

invalid-name : modificar para que los nombres de las variables globales proporocionadas en el ejercicio no se modifiquen.
line-too-long: modificar para que no salte aviso por línea muy larga, dado que en algunos casos se dificulta la lectura del código.
El resto eran opciones que venían desactivadas por defecto.

La puntuación obtenida fue: 9.76/10 tras documentar cada una de las funciones, módulos y test. La captura de pantalla puede encontrarse en la carpeta ./screenshots, donde ya hemos advertido al inicio del documento que mi usuario personal en mi ordenador es garji (de mi correo electrónico personal).

## Generación de la documentación
Para generar la documentación, hemos usado la librería pydoc (Narula, 2025), usando el siguiente comando (mostramos un ejemplo con el ejercicio 7):
```bash
pydoc -w exercises.ex7
```
Este paso se ha realizado para todos los archivos .py: config.py, main.py y todos los módulos contenidos en la carpeta ./exercises, siendo colocada dicha documentación en formato HTML en la carpeta ./doc. La captura de pantalla correspondiente se encuentra en la carpeta ./screenshots

## Comprobación de los tests
Los tests se han diseñado teniendo en cuenta que el resultado de la función fun_total_goals debe:
   - Devolver una tupla con números positivos o iguales a 0
   - Dicha tupla contiene solo números enteros (no decimales)
   - Los goles totales (sum_total) son el resultado de sumar los goles de los equipos locales y los visitantes 

Se devuelve un objeto booleano True si se cumplen las condiciones previamente descritas, y False en otro caso.
El test fue ejecutado de manera exitosa usando el comando:
```bash
python -m unittest src.tests.test_ex6
```
Y obteniendo la correcta ejecución de los mismos, la cual se puede comprobar en la carpeta ./screenshots

## Ficheros requirements.txt (incluir sólo las librerías asociadas al proyecto, no es preciso las librerías asociadas al linting, documentación, tests)
Generamos el archivo requirements.txt mediante el comando siguiente (The pip developers, s.f.):
```bash
pip freeze requirements.txt
```
Sin embargo, solo nos quedaremos con las librerías básicas, en contra de todas las generadas en el comando. La captura generada puede consultarse en ./screenshots

## LICENSE (licencia bajo la que se distribuye el código, podéis escoger la que queráis).
Para hacer el documento LICENSE hemos usado como referencia el que podemos encontrar en spatil47 (s.f.). La captura de pantalla asociada puede encontrarse en la carpeta ./sccreenshots

## Comandos para subir el proyecto a Github.
En mi caso, no dispongo de una cuenta académica para subir este proyecto, pero usaré mi propia cuenta personal.
En primer lugar, 

## Listado de referencias
- Amit, H. (2025). matplotlib axis labels. Medium. Recuperado el 8 de junio de 2026, de https://medium.com/@heyamit10/matplotlib-axis-labels-e434bec58348
- Bu, P. (2014). What does os.path.abspath(os.path.join(os.path.dirname(__file__), os.path.pardir)) mean? python. Recuperado el 8 de junio, de https://stackoverflow.com/questions/21005822/what-does-os-path-abspathos-path-joinos-path-dirname-file-os-path-pardir
- Corso, F. (2020). Setting Up Your Python Environment With Venv and requirements.txt. Frank's Blog. Recuperado el 10 de junio de 2026, de https://frankcorso.dev/setting-up-python-environment-venv-requirements.html
- Dyson, D. (2026). How I Mastered Fixing Python Code Red Underline Errors – A Complete Advanced Troubleshooting Guide With Proven Methods to Resolve Pylance, Linter, and IDE Configuration Issues in VS Code, PyCharm, and Professional Development Environments. Recuperado el 10 de junio de 2026, de https://dredyson.com/how-i-mastered-fixing-python-code-red-underline-errors-a-complete-advanced-troubleshooting-guide-with-proven-methods-to-resolve-pylance-linter-and-ide-configuration-issues-in-vs-code-pycharm-and/ 
- GeeksforGeeks. (2025). Using Apply in Pandas Lambda functions with multiple if statements. GeeksforGeeks. Recuperado el 8 de junio de 2026, de https://www.geeksforgeeks.org/using-apply-in-pandas-lambda-functions-with-multiple-if-statements/
- Mbambo, T. (2001). Argparse tutorial. Python Software Foundation. Recuperado el 9 de junio de 2026, de https://docs.python.org/3/howto/argparse.html
- Narula, M. (2025). Cómo usar pydoc en Python. Delftstack. Recuperado el 10 de junio de 2026, de https://www.delftstack.com/es/howto/python/pydoc-in-python/
- NetworkX developers. (2026). Geometric generator models. NetworkX Guides. Recuperado el 9 de junio de 2026, de https://networkx.org/nx-guides/content/generators/geometric.html
- Pandas development team. (s. f.-a). pandas.DataFrame.rename. Pandas documentation. Recuperado el 8 de junio de 2026, de https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.rename.html
- Pandas development team. (s. f.-b). pandas.concat. Pandas documentation. Recuperado el 8 de junio de 2026, de https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.concat.html
- Pandas development team. (s. f.-c). pandas.api.typing.DataFrameGroupBy.size. Pandas documentation. Recuperado el 8 de junio de 2026, de https://pandas.pydata.org/docs/reference/api/pandas.api.typing.DataFrameGroupBy.size.html
- Pandas development team. (s. f.-d). pandas.DataFrame.idmax. Pandas documentation. Recuperado el 8 de junio de 2026, de https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.idxmax.html
- Pandas development team. (s. f.-e). pandas.merge. Pandas documentation. Recuperado el 8 de junio de 2026, de https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.merge.html
- Pandas development team. (s. f.-f). pandas.Series.str.split. Pandas documentation. Recuperado el 8 de junio de 2026, de https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.str.split.html
- Python Software Foundation. (2001-a). sys — System-specific parameters and functions. Python 3 Documentation. Recuperado el 9 de junio de 2026, de https://docs.python.org/3/library/sys.html
- Python Software Foundation. (2001-b). The import system — Regular packages. Python 3 Documentation. Recuperado el 10 de junio de 2026, de https://docs.python.org/3/reference/import.html#regular-packages
- spatil47. (s.f.). license-templates. GitHub. Recuperado el 10 de junio de 2026, de https://github.com/licenses/license-templates/blob/master/templates/unlicense.txt
- sthenault (2014, 17 de marzo). How do I create a pylintrc file. Pregunta en StackOverflow. Recuperado el 9 de junio de 2026, de https://stackoverflow.com/questions/22448731/how-do-i-create-a-pylintrc-file
- The Matplotlib Development Team. (s.f.-a). matplotlib.pyplot.boxplot — Matplotlib 3.x documentation. Matplotlib. Recuperado el 8 de junio, de https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.boxplot.html
- The Matplotlib Development Team. (s.f.-b). matplotlib.pyplot.plot — Matplotlib 3.x documentation. Matplotlib. Recuperado el 8 de junio 2026, de https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html
- The pip developers. (s.f.). pip freeze. pip documentation v26.1.2. Recuperado el 10 de junio, de https://pip.pypa.io/en/stable/cli/pip_freeze/
- Universitat Oberta de Catalunya. (s.f.). Unidad 6: Testing, mantenimiento y despliegue [Notebook de curso]. GitLab. Recuperado el 9 de junio de 2026 de https://gitlab.com/UOC/eimt/prog_datasci_2/resources/unit_6.git