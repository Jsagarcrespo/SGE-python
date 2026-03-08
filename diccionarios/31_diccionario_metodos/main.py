# dict
lista_vacia = dict()

# zip
keys = ["nose", "tampoco"]
values =["dfsa", "dfas"]
lista_vacia = dict(zip(keys, values))
print(lista_vacia)

print("")
print("ejemplo items")
# items
print(lista_vacia.items())

print("")
print("ejemplo keys")
# keys
print(lista_vacia.keys())

print("")
print("ejemplo values")
# values
print(lista_vacia.values())

print("")
print("ejemplo copy")
# copy
copia_diccionario = lista_vacia.copy()
print("copia del diccionario: " , copia_diccionario)

print("")
print("ejemplo fromkey")
# fromkey
fr_key = dict.fromkeys(["nose","que","poner"],2)
print(fr_key)

#get
print("el primero valor es de: ", lista_vacia.get("nose"))

# pop
lista_vacia.pop("tampoco")
print("despues de pop y eliminar:", lista_vacia)

# setdefault
lista_vacia.setdefault("primera","cosa")
print(lista_vacia)

# update
lista_vacia.update({"nose" : "tampocose"})
print(lista_vacia)

lista_vacia.clear()
print(lista_vacia)







