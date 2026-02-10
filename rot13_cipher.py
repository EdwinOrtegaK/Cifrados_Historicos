from cesar_cipher import cesar_cifrar


def rot13(mensaje: str) -> str:
    return cesar_cifrar(mensaje, 13)

def main():
    print("ROT13")
    print("1. Cifrar mensaje")
    print("2. Descifrar mensaje")

    opcion = input("Seleccione una opción: ")

    if opcion not in ("1", "2"):
        print("Opción inválida.")
        return

    mensaje = input("Ingrese el mensaje: ")

    resultado = rot13(mensaje)

    if opcion == "1":
        print("\nMensaje cifrado usando ROT13:", resultado)
    else:
        print("\nMensaje descifrado usando ROT13:", resultado)

if __name__ == "__main__":
    main()
