import pygame
import random
import sys

pygame.init()

ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Piedra Papel Tijera - Thumb Fight")

# Colores
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

# Fuente
fuente = pygame.font.SysFont("Arial", 32)

# === CARGAR IMÁGENES ===
fondo = pygame.image.load("fondo_ring.png")

# Manos del jugador
mano_jugador = {
    "piedra": pygame.image.load("mano_jugador_piedra.png"),
    "papel": pygame.image.load("mano_jugador_papel.png"),
    "tijera": pygame.image.load("mano_jugador_tijera.png")
}

# Manos de la CPU
mano_cpu = {
    "piedra": pygame.image.load("mano_cpu_piedra.png"),
    "papel": pygame.image.load("mano_cpu_papel.png"),
    "tijera": pygame.image.load("mano_cpu_tijera.png")
}

# Opciones
opciones = ["piedra", "papel", "tijera"]

vida_jugador = 10
vida_cpu = 10

def mostrar_texto(texto, x, y, color=NEGRO):
    superficie = fuente.render(texto, True, color)
    pantalla.blit(superficie, (x, y))

def combate(jugador, cpu):
    if jugador == cpu:
        return "empate"
    elif (
        (jugador == "piedra" and cpu == "tijera") or
        (jugador == "papel" and cpu == "piedra") or
        (jugador == "tijera" and cpu == "papel")
    ):
        return "jugador"
    else:
        return "cpu"

def animacion_manos(carta_jugador, carta_cpu):
    x_jugador, y_jugador = 100, 200
    x_cpu, y_cpu = 500, 200
    velocidad = 10

    while x_jugador < 250:
        pantalla.blit(fondo, (0, 0))

        # Dibujar vidas
        mostrar_texto(f"Vida Jugador: {vida_jugador}", 50, 50)
        mostrar_texto(f"Vida CPU: {vida_cpu}", 550, 50)

        # Dibujar manos
        pantalla.blit(mano_jugador[carta_jugador], (x_jugador, y_jugador))
        pantalla.blit(mano_cpu[carta_cpu], (x_cpu, y_cpu))

        pygame.display.flip()
        pygame.time.delay(40)

        x_jugador += velocidad
        x_cpu -= velocidad

# === BUCLE PRINCIPAL ===
jugando = True
while jugando:
    pantalla.blit(fondo, (0, 0))

    mostrar_texto(f"Vida Jugador: {vida_jugador}", 50, 50)
    mostrar_texto(f"Vida CPU: {vida_cpu}", 550, 50)

    # Mostrar botones de opciones
    mostrar_texto("Elige: Piedra (1) - Papel (2) - Tijera (3)", 200, 500)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_1:
                eleccion_jugador = "piedra"
            elif evento.key == pygame.K_2:
                eleccion_jugador = "papel"
            elif evento.key == pygame.K_3:
                eleccion_jugador = "tijera"
            else:
                eleccion_jugador = None

            if eleccion_jugador:
                eleccion_cpu = random.choice(opciones)

                # Animación
                animacion_manos(eleccion_jugador, eleccion_cpu)

                # Resolver resultado
                resultado = combate(eleccion_jugador, eleccion_cpu)
                if resultado == "jugador":
                    vida_cpu -= 2
                elif resultado == "cpu":
                    vida_jugador -= 2

    # Revisar fin de partida
    if vida_jugador <= 0 or vida_cpu <= 0:
        pantalla.fill(BLANCO)
        if vida_jugador > 0:
            mostrar_texto("🎉 ¡Ganaste la partida!", 250, 250)
        else:
            mostrar_texto("💀 Perdiste, suerte la próxima.", 200, 250)
        pygame.display.flip()
        pygame.time.wait(3000)
        jugando = False

    pygame.display.flip()
