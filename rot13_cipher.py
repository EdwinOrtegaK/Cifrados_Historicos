from cesar_cipher import cesar_cifrar


def rot13(mensaje: str) -> str:
    return cesar_cifrar(mensaje, 13)

def main():
    mensaje = input("Ingrese el mensaje: ")

    cifrado = rot13(mensaje)
    print("\nMensaje cifrado usando ROT13: ", cifrado)

    original = rot13(cifrado)
    print("Mensaje original: ", original)


if __name__ == "__main__":
    main()
