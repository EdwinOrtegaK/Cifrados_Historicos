def analisis_frecuencia(mensaje: str) -> dict:
    frecuencias = {}

    for caracter in mensaje:
        if caracter.isalpha():
            letra = caracter.upper()

            if letra in frecuencias:
                frecuencias[letra] += 1
            else:
                frecuencias[letra] = 1

    return frecuencias

def mostrar_tabla_frecuencias(frecuencias: dict):
    total = sum(frecuencias.values())

    print("\nTabla de frecuencia de caracteres:")
    print("Letra | Frecuencia | Porcentaje")
    print("--------------------------------")

    for letra in sorted(frecuencias.keys()):
        cantidad = frecuencias[letra]
        porcentaje = (cantidad / total) * 100
        print(f"  {letra}   |     {cantidad:3d}    | {porcentaje:6.2f}%")

def main():
    mensaje = input("Ingrese el mensaje a analizar: ")

    frecuencias = analisis_frecuencia(mensaje)
    mostrar_tabla_frecuencias(frecuencias)


if __name__ == "__main__":
    main()
