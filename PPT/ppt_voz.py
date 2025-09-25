import random
import speech_recognition as sr

def escuchar_comando():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Decí: piedra, papel o tijera...")
        audio = r.listen(source)

    try:
        texto = r.recognize_google(audio, language="es-ES").lower()
        print("👉 Dijiste:", texto)

        if "piedra" in texto:
            return "Piedra"
        elif "papel" in texto:
            return "Papel"
        elif "tijera" in texto or "tijeras" in texto:
            return "Tijera"
        else:
            return None
    except Exception as e:
        print("⚠️ No entendí lo que dijiste:", e)
        return None

def jugar():
    opciones = ["Piedra", "Papel", "Tijera"]
    jugador = escuchar_comando()

    if not jugador:
        print("No se detectó jugada. Intenta de nuevo.")
        return

    cpu = random.choice(opciones)
    print(f"🧑 Tú: {jugador}  |  🤖 CPU: {cpu}")

    # Determinar ganador
    if jugador == cpu:
        print("🤝 Empate!")
    elif (jugador == "Piedra" and cpu == "Tijera") or \
         (jugador == "Papel" and cpu == "Piedra") or \
         (jugador == "Tijera" and cpu == "Papel"):
        print("🏆 ¡Ganaste!")
    else:
        print("💀 Perdiste...")

if __name__ == "__main__":
    while True:
        jugar()
        otra = input("¿Querés jugar otra vez? (s/n): ").lower()
        if otra != "s":
            break
