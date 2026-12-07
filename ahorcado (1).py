"""Juego del Ahorcado - Lógica de Programación (UIDE)
Uso de condicionales (if/elif/else) y bucles (while/for)."""
import random

# Palabras por nivel de dificultad
PALABRAS = {
    "facil": ["gato", "casa", "luz", "mesa", "sol"],
    "medio": ["python", "teclado", "usuario", "archivo", "pantalla"],
    "dificil": ["algoritmo", "repositorio", "inteligencia", "programacion"],
}
INTENTOS = {"facil": 8, "medio": 6, "dificil": 5}


def elegir_nivel():
    """Bucle que repite hasta que el usuario elija un nivel válido."""
    while True:
        nivel = input("Nivel (facil/medio/dificil): ").strip().lower()
        if nivel in PALABRAS:
            return nivel
        print("Nivel no válido, intenta de nuevo.")


def mostrar_progreso(palabra, adivinadas):
    """Devuelve la palabra con '_' en las letras aún no descubiertas."""
    resultado = ""
    for letra in palabra:  # bucle for recorre cada letra
        resultado += letra + " " if letra in adivinadas else "_ "
    return resultado.strip()


def jugar():
    nivel = elegir_nivel()
    palabra = random.choice(PALABRAS[nivel])
    intentos = INTENTOS[nivel]
    adivinadas, falladas = set(), set()

    # Bucle principal: continúa mientras queden intentos y falten letras
    while intentos > 0:
        print("\n" + mostrar_progreso(palabra, adivinadas))
        print(f"Intentos: {intentos} | Falladas: {' '.join(sorted(falladas))}")

        # Condicional: si ya no hay guiones bajos, el jugador ganó
        if all(l in adivinadas for l in palabra):
            print("¡Ganaste! 🎉")
            return True

        letra = input("Letra: ").strip().lower()
        if len(letra) != 1 or not letra.isalpha():
            print("Escribe solo una letra.")
        elif letra in adivinadas or letra in falladas:
            print("Ya probaste esa letra.")
        elif letra in palabra:
            adivinadas.add(letra)
            print("¡Bien!")
        else:
            falladas.add(letra)
            intentos -= 1
            print("Letra incorrecta.")

    print(f"\nPerdiste. La palabra era: {palabra}")
    return False


def main():
    victorias = partidas = 0
    while True:  # bucle para jugar varias rondas
        partidas += 1
        if jugar():
            victorias += 1
        print(f"Puntaje: {victorias}/{partidas}")
        if input("¿Jugar otra vez? (s/n): ").strip().lower() != "s":
            print("¡Hasta luego!")
            break


if __name__ == "__main__":
    main()
