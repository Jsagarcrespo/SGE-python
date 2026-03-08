
string = "tu clave es: 1540"
nuevo_string = ""

for char in string:
    if char.isdigit():
        nuevo_string += "X"
    else:
        nuevo_string += char

print(nuevo_string)


