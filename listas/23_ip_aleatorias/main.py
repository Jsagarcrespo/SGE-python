import random

def validar_ip(ip: str) -> bool:
    partes = ip.split(".")
    if len(partes) != 4:
        return False
    for parte in partes:
        if parte == "" or not parte.isdigit():
            return False
        numero = int(parte)
        if numero < 0 or numero > 255:
            return False
        if str(numero) != parte:
            return False
    return True

def clase_ip(ip: str) -> str:
    primer_octeto = int(ip.split(".")[0])
    if 1 <= primer_octeto <= 126:
        return "Clase A"
    elif 128 <= primer_octeto <= 191:
        return "Clase B"
    elif 192 <= primer_octeto <= 223:
        return "Clase C"
    elif 224 <= primer_octeto <= 239:
        return "Clase D (Multicast)"
    elif 240 <= primer_octeto <= 255:
        return "Clase E (Experimental)"
    else:
        return "Clase desconocida"

def generar_ips(n=10):
    lista_ips = []
    while len(lista_ips) < n:
        ip = ".".join(str(random.randint(0, 255)) for _ in range(4))
        if validar_ip(ip):
            lista_ips.append(ip)
    return lista_ips

ips = generar_ips(10)
for ip in ips:
    print(f"{ip} → {clase_ip(ip)}")
