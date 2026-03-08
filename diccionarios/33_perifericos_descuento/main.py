precios = {
    "teclado":13, "raton":9, "impresora":35, "escaner":25
}

def aplicar_descuento(diccionario, descuento):
    return {
        producto: precio - (precio * descuento / 100)
        for producto, precio in diccionario.items()
    }

descuento = float(input("Introduce el descuento: "))

productos_descuento = aplicar_descuento(precios, descuento)

for producto in precios:
    print(
        f"{producto} → Antes: {precios[producto]} € "
        f"-- Ahora: {round(productos_descuento[producto], 2)} €"
    )
