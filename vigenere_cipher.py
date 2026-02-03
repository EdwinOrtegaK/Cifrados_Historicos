def _letra_a_desplazamiento(letra: str) -> int:
    if 'A' <= letra <= 'Z':
        return ord(letra) - ord('A')
    elif 'a' <= letra <= 'z':
        return ord(letra) - ord('a')
    else:
        raise ValueError("La clave debe contener solo letras")


def vigenere_cifrar(mensaje: str, clave: str) -> str:
    resultado = ""
    indice_clave = 0

    if len(clave) == 0:
        raise ValueError("La clave no puede estar vacía")

    for caracter in mensaje:
        if caracter.isalpha():
            k = _letra_a_desplazamiento(clave[indice_clave % len(clave)])

            if 'A' <= caracter <= 'Z':
                base = ord('A')
                nuevo = base + ((ord(caracter) - base + k) % 26)
                resultado += chr(nuevo)
            else:
                base = ord('a')
                nuevo = base + ((ord(caracter) - base + k) % 26)
                resultado += chr(nuevo)

            indice_clave += 1
        else:
            resultado += caracter

    return resultado


def vigenere_descifrar(mensaje: str, clave: str) -> str:
    resultado = ""
    indice_clave = 0

    if len(clave) == 0:
        raise ValueError("La clave no puede estar vacía")

    for caracter in mensaje:
        if caracter.isalpha():
            k = _letra_a_desplazamiento(clave[indice_clave % len(clave)])

            if 'A' <= caracter <= 'Z':
                base = ord('A')
                nuevo = base + ((ord(caracter) - base - k) % 26)
                resultado += chr(nuevo)
            else:
                base = ord('a')
                nuevo = base + ((ord(caracter) - base - k) % 26)
                resultado += chr(nuevo)

            indice_clave += 1
        else:
            resultado += caracter

    return resultado
x
def main():
    mensaje = input("Ingrese el mensaje: ")
    clave = input("Ingrese una palabra para la clave: ")

    cifrado = vigenere_cifrar(mensaje, clave)
    print("\nMensaje cifrado: ", cifrado)

    descifrado = vigenere_descifrar(cifrado, clave)
    print("Mensaje descifrado: ", descifrado)


if __name__ == "__main__":
    main()
