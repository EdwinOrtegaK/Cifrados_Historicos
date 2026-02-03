def cifrado_cesar(mensaje: str, desplazamiento: int) -> str:
    resultado = ""

    k = desplazamiento % 26

    for caracter in mensaje:
        if 'A' <= caracter <= 'Z':
            base = ord('A')
            nuevo = base + ((ord(caracter) - base + k) % 26)
            resultado += chr(nuevo)
        elif 'a' <= caracter <= 'z':
            base = ord('a')
            nuevo = base + ((ord(caracter) - base + k) % 26)
            resultado += chr(nuevo)
        else:
            resultado += caracter

    return resultado


def decifrado_cesar(mensaje: str, desplazamiento: int) -> str:
    resultado = ""

    k = desplazamiento % 26

    for caracter in mensaje:
        if 'A' <= caracter <= 'Z':
            base = ord('A')
            nuevo = base + ((ord(caracter) - base - k) % 26)
            resultado += chr(nuevo)
        elif 'a' <= caracter <= 'z':
            base = ord('a')
            nuevo = base + ((ord(caracter) - base - k) % 26)
            resultado += chr(nuevo)
        else:
            resultado += caracter

    return resultado

mensaje = input("Ingrese un mensaje a cifrar: ")
k = int(input("Ingrese un número entero para el desplazamiento: "))

cifrado = cifrado_cesar(mensaje, k)
descifrado = decifrado_cesar(cifrado, k)

print("\nMensaje cifrado: ", cifrado)
print("\nMensaje decifrado: ", descifrado)
