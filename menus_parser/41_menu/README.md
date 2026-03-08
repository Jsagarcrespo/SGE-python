# Menú con termcolor y pyfiglet 

Crea un proyecto nuevo en Python y un nuevo fichero py.

El programa principal (main) debe mostrar un menú para elegir la función que se desea ejecutar. Estas funciones se definirán más adelante, en los siguientes puntos.

Vamos a crear una cabecera “bonita” con las bibliotecas termcolor y pyfiglet:

- Termcolor: Añade color al texto
- Pyfiglet: Crea títulos con texto ASCII Termcolor

**Termcolor**

```python
from termcolor import colored as clrd
print(clrd("Texto con color", 'blue'))
```
**Pyfiglet**

```python
from pyfiglet import Figlet as fglt
f = fglt(font='standard')
print (f.renderText("PRACTICA"))
```
> Desde la terminal podemos ver las diferentes fuentes con *pyfiglet -l*

**Combinar color y texto**

```python
from pyfiglet import Figlet as fglt
from termcolor import colored as clrd
f = fglt(font='standard')
print (clrd(f.renderText("PRACTICA"),'blue'))
```