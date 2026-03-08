datos_usuario = {}

nombre_usuario = input("Nombre: ")
datos_usuario["nombre"] = nombre_usuario
print(datos_usuario)

edad_usuario = input("Edad: ")
datos_usuario["edad"] = edad_usuario
print(datos_usuario)

genero_usuario = input("Sexo: ")
datos_usuario["sexo"] = genero_usuario
print(datos_usuario)

numero_contacto = input("Telefono: ")
datos_usuario["telefono"] = numero_contacto
print(datos_usuario)

email_usuario = input("Correo electronico: ")
datos_usuario["correo"] = email_usuario
print(datos_usuario)

domicilio_usuario = input("Direccion: ")
datos_usuario["direccion"] = domicilio_usuario
print(datos_usuario)

print("\nDiccionario final:")
print(datos_usuario)
