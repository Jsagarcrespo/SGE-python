
def validar_nom(nom):
    if len(nom) < 6:
        return "Nombre debe tener mas de 6 caracteres"

    if len(nom) > 12:
        return "El nombre no puede tener mas de 12 caracteres"

    if not nom.isalnum():
        return "tiene que tener algun numero"

    return True

print(validar_nom("abe"))
print(validar_nom("dfsassfsfsadf"))
print(validar_nom("fdsasfda1212"))