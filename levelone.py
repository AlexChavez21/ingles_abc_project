import random
import time
abc = {
    'a': 'ei',
    'b': 'bi',
    'c': 'si',
    'd': 'di',
    'e': 'i',
    'f': 'ef',
    'g': 'yi',
    'h': 'eich',
    'i': 'ai',
    'j': 'yei',
    'k': 'kei',
    'l': 'el',
    'm': 'em',
    'n': 'en',
    'o': 'ou',
    'p': 'pi',
    'q': 'kiu',
    'r': 'ar',
    's': 'es',
    't': 'ti',
    'u': 'iu',
    'v': 'vi',
    'w': 'dabliu',
    'x': 'eks',
    'y': 'uai',
    'z': 'zi'
}

def nivel1():
    print("\n--- Nivel 1: Sin tiempo ---")
    letras = list(abc.keys())
    random.shuffle(letras)
    correctas = []
    incorrectas = []

    for letra in letras:
        print(f"\n¿Cuál es la pronunciación en inglés de la letra '{letra.upper()}'?")
        respuesta = input("Pronunciación: ").strip().lower()
        if respuesta == abc[letra]:
            print("¡Correcto!")
            correctas.append(letra)
        else:
            print(f"Incorrecto. La pronunciación correcta es '{abc[letra]}'")
            incorrectas.append(letra)

    print("\n--- Resultados ---")
    print(f"Correctas ({len(correctas)}): {', '.join([l.upper() for l in correctas])}")
    print(f"Incorrectas ({len(incorrectas)}): {', '.join([l.upper() for l in incorrectas])}")

def nivel2():
    print("\n--- Nivel 2: Con tiempo límite (1.5 minutos) ---")
    letras = list(abc.keys())
    random.shuffle(letras)
    correctas = []
    incorrectas = []
    tiempo_inicio=time.time()
    tiempo_limite=60
    
    for letra in letras:
        tiempo_actual=time.time()
        if tiempo_actual - tiempo_inicio > tiempo_limite:
            print("\n⏰ ¡Se acabó el tiempo!")
            break
        print(f"\n¿Cuál es la pronunciación en inglés de la letra '{letra.upper()}'?")
        respuesta = input("Pronunciación: ").strip().lower()
        if respuesta == abc[letra]:
            print("¡Correcto!")
            correctas.append(letra)
        else:
            print(f"Incorrecto. La pronunciación correcta es '{abc[letra]}'")
            incorrectas.append(letra)

    print("\n--- Resultados ---")
    print(f"Correctas ({len(correctas)}): {', '.join([l.upper() for l in correctas])}")
    print(f"Incorrectas ({len(incorrectas)}): {', '.join([l.upper() for l in incorrectas])}")

def nivel3():
    print("\n--- Nivel 3: Con tiempo récord ---")
    letras = list(abc.keys())
    records = []
    while True:
        try:
            print("\n1. Empezar")
            print("2. Ver records")
            print("3. Salir")
            opcion3 = int(input("Elige una opción: "))
            if opcion3 == 1:
                random.shuffle(letras)
                correctas = []
                incorrectas = []
                inicio = time.time()
                for letra in letras:
                    print(f"\n¿Cuál es la pronunciación en inglés de la letra '{letra.upper()}'?")
                    respuesta = input("Pronunciación: ").strip().lower()
                    if respuesta == abc[letra]:
                        print("¡Correcto!")
                        correctas.append(letra)
                    else:
                        print(f"Incorrecto. La pronunciación correcta es '{abc[letra]}'")
                        incorrectas.append(letra)
                fin = time.time()
                tiempo_total = fin - inicio
                records.append({
                    "tiempo": tiempo_total,
                    "correctas": correctas.copy(),
                    "incorrectas": incorrectas.copy()
                })
                print("\n--- Resultados ---")
                print(f"Correctas ({len(correctas)}): {', '.join([l.upper() for l in correctas])}")
                print(f"Incorrectas ({len(incorrectas)}): {', '.join([l.upper() for l in incorrectas])}")
                print(f"⏱️ Tiempo total: {tiempo_total:.2f} segundos")
            elif opcion3 == 2:
                if records:
                    print("\n--- Records ---")
                    for i, record in enumerate(sorted(records, key=lambda x: x["tiempo"]), 1):
                        print(f"\nIntento {i}:")
                        print(f"  Tiempo: {record['tiempo']:.2f} segundos")
                        print(f"  Correctas ({len(record['correctas'])}): {', '.join([l.upper() for l in record['correctas']])}")
                        print(f"  Incorrectas ({len(record['incorrectas'])}): {', '.join([l.upper() for l in record['incorrectas']])}")
                else:
                    print("Aún no hay records.")
            elif opcion3 == 3:
                return
            else:
                print("Opción no válida")
        except ValueError:
            print("Por favor, ingresa un valor válido.")


def main():
    print("Bienvenido al juego del abecedario en inglés.")
    while True:
        print("\n1. Nivel 1: sin tiempo")
        print("2. Nivel 2: con tiempo limite (1 minuto)")
        print("3. Nivel 3: con tiempo record (para ver cual es tu mejor tiempo)")
        print("4. Salir del juego")
        try:
            menu = int(input("Elige un modo: "))
            if menu == 1:
                nivel1()
            elif menu == 2:
                nivel2()
            elif menu == 3:
                nivel3()
            elif menu == 4:
                print("¡Hasta luego!")
                break
            else:
                print("Por favor, ingresa una opción válida.")
        except ValueError:
            print("Por favor, ingresa un valor válido.")

if __name__ == "__main__":
    main()