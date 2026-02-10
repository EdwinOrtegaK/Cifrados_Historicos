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
    opcion = input("Ingrese 'c' para cifrar o 'd' para descifrar: ").lower()

    mensaje = input("Ingrese el mensaje: ")
    k = int(input("Ingrese el desplazamiento (k): "))

    if opcion == 'c':
        print("\nMensaje cifrado:", cesar_cifrar(mensaje, k))
    elif opcion == 'd':
        print("\nMensaje descifrado:", cesar_descifrar(mensaje, k))
    else:
        print("Opción inválida.")


if __name__ == "__main__":
    main()

