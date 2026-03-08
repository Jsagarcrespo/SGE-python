# Crear parser: añadir opciones y/o argumentos en la ejecución de una función de Python

En lugar de argumentos, podemos añadir opciones o argumentos a la hora de ejecutar un script
de Python, como se ha hecho cuando hemos trabajado con comandos (grep, find, ls...).
La diferencia es, que debemos ejecutar la función desde la terminal y no desde el editor (PyCharm).
> Usaremos la biblioteca “optparse”

```python
import optparse 
parser=optparse.OptionParser()
parser.add_option("-c", "--cccc", dest="opt_arg1", help="Explicación opt/arg1")
parser.add_option("-d","--dddd", dest="opt_arg2", help="Explicación opt/arg2")
(opciones, argumentos) = parser.parse_args() #Para guardar opciones y argumentos definidos en las líneas anteriores.
```

Si lo definimos como en el código interior, podemos acceder a las opciones concretas del siguiente modo:
	- opciones.opt_arg1
	- opciones.opt_arg2
**add_option:** añadimos opciones para poder utilizarlas a la hora de ejecutar el script de Python. Podemos añadir más de una.
	- dest: Será el nombre de la opción que añadamos
	- help: Explicación de la opción. Lo que leeremos cuando escribamos --help

Podríamos obtener valor en la variable argumentos, si los indicáramos acompañados de las opciones.
```python
print(opciones.opt_arg1)
print(opciones.opt_arg2)
print(argumentos)
```

1. Crea un nuevo fichero dentro del mismo proyecto y prueba el código que se indica arriba. Ejecútalo usando la terminal de PyCharm o desde la terminal.

2. Crea un nuevo fichero dentro del proyecto. Pero no definas ninguna función.
	- Crea un parser y añade una opción para poder introducir la clase de la IP a la hora de ejecutar el script desde la terminal.
	- Aprovecha la función implementada en el Ejercicio 2-a
	```python
	parser.add_option("-c",dest="clase", help="Clase de IP {A/a, B/b o C/c}.")
	```
3. Comenta el código del punto anterior. Aprovechando el mismo fichero, ahora definiremos una función con la que crearemos el parser para poder añadir opciones y ejecutarlo de una manera más limpia.
Aprovecharemos, así mismo, la función creada en el Ejercicio 2-a

4. La biblioteca optparse está obsoleta desde la versión 3.2. Aunque sigue pudiéndose utilizar, se recomienda usar la biblioteca argparse en su lugar.
Modifica la función de arriba utilizando la biblioteca argparse. Teniendo en cuenta lo siguiente:
	- El objeto “parser” lo conseguimos con ArgumentParser().
	- El método add_option es igual, pero se llama add_argument.
	- El método parse_args() sólo devuelve opciones, no argumentos.


