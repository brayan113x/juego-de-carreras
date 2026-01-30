# ---------------- IMPORTACIÓN DE LIBRERÍAS ----------------
import pygame
import random
import sys


# ---------------- INICIALIZACIÓN DE PYGAME ----------------
pygame.init()


# ---------------- CONFIGURACIÓN DE LA VENTANA ----------------
ANCHO, ALTO = 800, 600
VENTANA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego de Carreras")


# Reloj del juego (controla los FPS)
RELOJ = pygame.time.Clock()


# ---------------- COLORES ----------------
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
GRIS = (120, 120, 120)
ROJO = (200, 0, 0)
AZUL = (0, 0, 200)
VERDE = (0, 150, 0)


# Fuente del juego (fuente por defecto, tamaño 36)
FUENTE = pygame.font.SysFont(None, 36)


# ---------------- FUNCIÓN PARA MOSTRAR TEXTO ----------------
def mostrar_texto(texto, x, y, color=BLANCO):
    """Dibuja texto en la pantalla"""
    img = FUENTE.render(texto, True, color)
    VENTANA.blit(img, (x, y))


# ---------------- MENÚ PRINCIPAL ----------------
def menu_principal():
    while True:
        VENTANA.fill(NEGRO)
        mostrar_texto("JUEGO DE CARRERAS", 270, 200)
        mostrar_texto("ENTER - Iniciar", 310, 260)
        mostrar_texto("ESC - Salir", 330, 300)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        pygame.display.flip()
        RELOJ.tick(60)


# ---------------- MENÚ DE PAUSA ----------------
def menu_pausa():
    while True:
        VENTANA.fill(NEGRO)
        mostrar_texto("PAUSA", 360, 220)
        mostrar_texto("ENTER - Continuar", 280, 270)
        mostrar_texto("M - Menú principal", 260, 310)
        mostrar_texto("ESC - Salir", 320, 350)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return "continuar"
                if evento.key == pygame.K_m:
                    return "menu"
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        pygame.display.flip()
        RELOJ.tick(60)


# ---------------- CREACIÓN DE ENEMIGOS ----------------
def crear_enemigo():
    """Crea un enemigo en una posición aleatoria dentro de la pista"""
    x = random.randint(220, 540)
    y = -60
    return pygame.Rect(x, y, 40, 60)


# ---------------- DIBUJO DE LA PISTA ----------------
def dibujar_pista():
    VENTANA.fill(VERDE)                      # Césped
    pygame.draw.rect(VENTANA, GRIS, (200, 0, 400, ALTO))  # Carretera
    pygame.draw.line(VENTANA, BLANCO, (400, 0), (400, ALTO), 4)  # Línea central


# ---------------- PANTALLA DE GAME OVER ----------------
def game_over(puntaje):
    while True:
        VENTANA.fill(NEGRO)
        mostrar_texto("GAME OVER", 330, 220, ROJO)
        mostrar_texto(f"Puntaje final: {puntaje}", 290, 260)
        mostrar_texto("ENTER - Menú", 300, 310)
        mostrar_texto("ESC - Salir", 320, 350)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        pygame.display.flip()
        RELOJ.tick(60)


# ---------------- JUEGO PRINCIPAL ----------------
def juego():
    auto = pygame.Rect(380, 480, 40, 60)  # Auto del jugador
    enemigos = []                         # Lista de enemigos
    vidas = 3
    puntaje = 0
    velocidad_auto = 5
    velocidad_enemigos = 4

    jugando = True
    while jugando:
        RELOJ.tick(60)
        dibujar_pista()

        # Eventos del teclado y ventana
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    opcion = menu_pausa()
                    if opcion == "menu":
                        return

        # Movimiento del auto (limitado a la pista)
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_a] and auto.left > 200:
            auto.x -= velocidad_auto
        if teclas[pygame.K_d] and auto.right < 600:
            auto.x += velocidad_auto
        if teclas[pygame.K_w]:
            auto.y -= velocidad_auto
        if teclas[pygame.K_s]:
            auto.y += velocidad_auto

        # Aumento del puntaje con el tiempo
        puntaje += 1

        # Incremento de dificultad
        if puntaje % 500 == 0:
            velocidad_enemigos += 1

        # Generación aleatoria de enemigos
        frecuencia = max(15, 40 - puntaje // 500)
        if random.randint(1, frecuencia) == 1:
            enemigos.append(crear_enemigo())

        # Movimiento y colisiones de enemigos
        for enemigo in enemigos[:]:
            enemigo.y += velocidad_enemigos
            if enemigo.y > ALTO:
                enemigos.remove(enemigo)

            if auto.colliderect(enemigo):
                enemigos.remove(enemigo)
                vidas -= 1
                if vidas == 0:
                    jugando = False

        # Dibujo de elementos
        pygame.draw.rect(VENTANA, AZUL, auto)
        for enemigo in enemigos:
            pygame.draw.rect(VENTANA, ROJO, enemigo)

        # HUD
        mostrar_texto(f"Vidas: {vidas}", 20, 20)
        mostrar_texto(f"Puntaje: {puntaje}", 20, 60)

        pygame.display.flip()

    game_over(puntaje)


# ---------------- PROGRAMA PRINCIPAL ----------------
while True:
    menu_principal()
    juego()
