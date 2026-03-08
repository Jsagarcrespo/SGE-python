import random

clase = input("Escribe la clase de IP (A, B o C): ").upper()

if clase == "A":
    primer = random.randint(1, 126)
elif clase == "B":
    primer = random.randint(128, 191)
elif clase == "C":
    primer = random.randint(192, 223)
else:
    print("Clase inválida")
    exit()

ip = f"{primer}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(0,255)}"
print("IP aleatoria:", ip)
