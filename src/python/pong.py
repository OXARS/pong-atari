# =========================================
# PROYECTO: ATARI PONG
# Autor: Oscar
# Descripción:
# Juego tipo Pong usando estructuras
# lógicas, funciones y ciclos repetitivos.
# =========================================

import pygame
import sys
import random

# ---------------------------
# CONFIGURACIÓN INICIAL
# ---------------------------
pygame.init()

WIDTH = 640
HEIGHT = 360
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Atari Pong - Oscar")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# ---------------------------
# VARIABLES DEL JUEGO
# ---------------------------

# Paletas
p1_y = HEIGHT // 2 - 40
p2_y = HEIGHT // 2 - 40
paddle_width = 10
paddle_height = 80
paddle_speed = 5

# Pelota
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_speed_x = 4
ball_speed_y = 4

# Puntajes
score1 = 0
score2 = 0
WIN_SCORE = 3

running = True


# ---------------------------
# FUNCIÓN PARA REINICIAR PELOTA
# ---------------------------
def reset_ball():
    global ball_x, ball_y, ball_speed_x, ball_speed_y
    ball_x = WIDTH // 2
    ball_y = HEIGHT // 2
    # Cambiar dirección aleatoriamente
    ball_speed_x = random.choice([4, -4])
    ball_speed_y = random.choice([4, -4])


# ---------------------------
# FUNCIÓN PARA MOSTRAR MENSAJE FINAL
# ---------------------------
def show_winner(text):
    message = font.render(text, True, (255, 255, 255))
    screen.blit(message, (WIDTH // 2 - 100, HEIGHT // 2 - 20))
    pygame.display.flip()
    pygame.time.delay(2000)


# ===========================
# LOOP PRINCIPAL (WHILE)
# ===========================
while running:

    # Control de eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Captura de teclas
    keys = pygame.key.get_pressed()

    # Movimiento de paletas
    if keys[pygame.K_w]:
        p1_y -= paddle_speed

    if keys[pygame.K_s]:
        p1_y += paddle_speed

    if keys[pygame.K_UP]:
        p2_y -= paddle_speed

    if keys[pygame.K_DOWN]:
        p2_y += paddle_speed

    # Limitar dentro de pantalla
    p1_y = max(0, min(HEIGHT - paddle_height, p1_y))
    p2_y = max(0, min(HEIGHT - paddle_height, p2_y))

    # Movimiento de pelota
    ball_x += ball_speed_x
    ball_y += ball_speed_y

    # Rebotes arriba/abajo
    if ball_y <= 0 or ball_y >= HEIGHT - 8:
        ball_speed_y *= -1

    # Colisión con paletas
    if ball_x <= 20 and p1_y < ball_y < p1_y + paddle_height:
        ball_speed_x *= -1

    if ball_x >= WIDTH - 20 and p2_y < ball_y < p2_y + paddle_height:
        ball_speed_x *= -1

    # Sistema de puntaje
    if ball_x < 0:
        score2 += 1
        reset_ball()

    if ball_x > WIDTH:
        score1 += 1
        reset_ball()

    # Condición de victoria
    if score1 == WIN_SCORE:
        show_winner("Jugador 1 Gana!")
        running = False

    if score2 == WIN_SCORE:
        show_winner("Jugador 2 Gana!")
        running = False

    # Dibujar elementos
    screen.fill((0, 0, 0))

    # Paletas
    pygame.draw.rect(screen, (255, 255, 255),
                     (10, p1_y, paddle_width, paddle_height))

    pygame.draw.rect(screen, (255, 255, 255),
                     (WIDTH - 20, p2_y, paddle_width, paddle_height))

    # Pelota
    pygame.draw.circle(screen, (255, 255, 255),
                       (ball_x, ball_y), 8)

    # Puntajes
    text1 = font.render(str(score1), True, (255, 255, 255))
    text2 = font.render(str(score2), True, (255, 255, 255))

    screen.blit(text1, (WIDTH // 4, 20))
    screen.blit(text2, (WIDTH * 3 // 4, 20))

    # Actualizar pantalla
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()