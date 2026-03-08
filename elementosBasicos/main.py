
# ejercicio 1
print("Hola mundo")

# ejercicio 2
nom = "sagar"
print("Hola " + nom)


# ejercico 3
nombre = input("Introduce tu nombre: ")
print("Hola " + nombre)


# ejercicio 4
nombre = input("Introduce tu nombre: ")
edad = int(input("Introduce tu edad: "))
print("Hola " + nombre + " de " + str(edad))


# ejercicio 5
num1 = 4
num2 = 5

def MayoroMenor(num1, num2):
    if num1 > num2:
        print(f"el {num1} es mayor que {num2}")
    else:
        print(f"el {num2} es mayor que {num1}")

MayoroMenor(num1, num2)



# ejercicio 6
num = [1, 3, 10]

for n in num:
    if 0 > n < 10:
        print(f"{n} esta entre los 0 y 10")
    else:
        print(f"{n} no esta entre los 0 y 10")



# ejercicio 7
numParoImp = int(input("introduce un numero: "))


def  NumParoImpar(num):
    if num % 2 == 0 :
        print(f"el numero {num} es par")
        return True
    else:
        print(f"el numero {num} es impar")
        return False

NumParoImpar(numParoImp)



# ejercicio 8
numPrimo = int(input("Introduce un número: "))

def Numprimo(num):
    if num < 2:
        return False

    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

if Numprimo(numPrimo):
    print(f"el numero {numPrimo} es primo")
else:
    print(f"el numero {numPrimo} no es primo")



# ejercicio 9

num = 1

while(num != 201):
    if NumParoImpar(num):
        pass

    num += 1

# ejercicio 10

for i in range(1,200):
    if not NumParoImpar(i):
        pass



# ejerciocio 11

respuestas = ["a) París", "b) Nimes", "c) Montpellier", "d) Lyon"]
acierto = ["True", "False", "False", "False"]


print(respuestas)


while True:
    respuesta = int(input("¿Cuál es la capital de Francia?(0-3)"))
    indice_acierto = acierto.index("True")

    if respuesta == indice_acierto:
        print("has acertado")
        break
    else:
        print("has fallado")



# ejercicio 12

def es_palindromo(palabra):
    palabra = palabra.lower().replace(" ","")
    caracteres = list(palabra)

    inicio = 0
    fin = len(caracteres) -1

    while inicio < fin:
        if caracteres[inicio] != caracteres[fin]:
            return False

        inicio += 1
        fin -= 1

        return True

    print(es_palindromo(ojo))
    print(es_palindromo(ocho))
    print(es_palindromo(radar))



# ejercicio 13

def fibonacci(n):
    a = 0
    b = 1

    for pa in range(n):
        print(a, end=" ")

        temp = a + b
        a = b
        b = temp

resul = int(input("hasta que secuencia quieres mostrar: "))
fibonacci(resul)



# ejercicio 14

import datetime
def saludo():
     nom = input("Nombre: ")
     edad = int(input("Edad: "))

     anio_actual = datetime.datetime.now().year
     ani_nacim = anio_actual - edad

     print("hola " + nom + ", naciste en año " + str(ani_nacim))

saludo()

# ejercicio 15

import random

dado1 = random.randint(1,6)
dado2 = random.randint(1,6)

print("resultado d1: " + str(dado1))
print("resultado d2: " + str(dado2))



