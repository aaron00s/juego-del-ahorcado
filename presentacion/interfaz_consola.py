"""Capa de presentación: muestra el menú, el tablero y los mensajes; lee lo que escribe el jugador."""

SEPARADOR = "=" * 40


def mostrar_menu():
    """Muestra el menú principal (RF01)."""
    print()
    print(SEPARADOR)
    print("        JUEGO DEL AHORCADO")
    print(SEPARADOR)
    print("  1. Jugar")
    print("  2. Ver instrucciones")
    print("  3. Salir")
    print(SEPARADOR)


def leer_opcion():
    """Lee la opción elegida en el menú."""
    return input("Elige una opción (1-3): ").strip()


def mostrar_instrucciones():
    """Muestra las reglas del juego (RF02)."""
    print()
    print(SEPARADOR)
    print("            INSTRUCCIONES")
    print(SEPARADOR)
    print("1. El computador elige una palabra secreta al azar.")
    print("2. La palabra se muestra oculta con guiones bajos: _ _ _ _")
    print("3. Tienes 6 vidas. En cada turno escribe UNA letra.")
    print("4. Si la letra está en la palabra, se revelan todas sus posiciones.")
    print("5. Si no está, pierdes una vida y se dibuja una parte del muñeco.")
    print("6. Ganas si descubres la palabra; pierdes si te quedas sin vidas.")
    print("Las letras repetidas o inválidas no te quitan vidas.")
    print(SEPARADOR)
    input("Presiona Enter para volver al menú...")


def mostrar_tablero(dibujo, palabra_oculta, vidas, letras_usadas):
    """Muestra el estado del turno: dibujo, palabra oculta, vidas y letras usadas (RF04)."""
    print(dibujo)
    print(f"Palabra: {palabra_oculta}")
    print(f"Vidas:   {vidas}")
    usadas = ", ".join(letras_usadas) if letras_usadas else "(ninguna)"
    print(f"Letras usadas: {usadas}")


def leer_letra():
    """Lee el texto que escribe el jugador en su turno (RF05)."""
    return input("Ingresa una letra: ")


def mostrar_mensaje(mensaje):
    """Muestra un mensaje al jugador."""
    print(f">> {mensaje}")


def preguntar_si_no(pregunta):
    """Hace una pregunta de sí o no hasta recibir S o N. Devuelve True si es S."""
    while True:
        respuesta = input(f"{pregunta} (S/N): ").strip().upper()
        if respuesta == "S":
            return True
        if respuesta == "N":
            return False
        mostrar_mensaje("Respuesta no válida. Escribe S o N.")


def mostrar_despedida():
    """Muestra el mensaje de despedida al salir (RF10)."""
    print()
    print("¡Gracias por jugar! Hasta pronto.")
