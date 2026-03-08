num = 255255255
num_con_punto = str(num)

bloques = [num_con_punto[i:i+3]

for i in range(0, len(num_con_punto),3)]

resul = ".".join(bloques)

print(resul)
