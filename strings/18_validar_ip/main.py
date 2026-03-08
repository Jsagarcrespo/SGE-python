
def validar_ip(ip):
    partes = ip.split(".")

    if len(partes) != 4:
        return False

    for parte in partes:
        if parte == "":
            return False

        if not parte.isdigit():
            return False


        numero = int(parte)

        if numero <0 or numero > 255:
            return False


        if str(numero) != parte:
            return False

    return True


introducir_ip = input("introduce la ip: ")

print(validar_ip(introducir_ip))