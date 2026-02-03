def cesar_cifrar(mensaje: str, desplazamiento: int) -> str:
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


def cesar_descifrar(mensaje: str, desplazamiento: int) -> str:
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

def main():
    mensaje = input("Ingrese un mensaje a cifrar: ")
    k = int(input("Ingrese un número entero para el desplazamiento: "))

    cifrado = cesar_cifrar(mensaje, k)
    print("\nMensaje cifrado: ", cifrado)

    descifrado = cesar_descifrar(cifrado, k)
    print("Mensaje descifrado: ", descifrado)


if __name__ == "__main__":
    main()

