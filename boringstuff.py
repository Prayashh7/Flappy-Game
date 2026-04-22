import pygame
import sys
import os
import random
from time import sleep

pygame.init()

pygame.display.set_caption("Flappy Bird")

win_width = 400
win_height = 600
win = pygame.display.set_mode((win_width, win_height))

font_path = os.path.join("fonts", "font.otf")

font = pygame.font.SysFont("consolas", 60, True)
font2 = pygame.font.SysFont("consolas", 30, True)
font3 = pygame.font.SysFont("consolas", 20, True)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

piller_img = pygame.image.load(os.path.join("piller.png"))
piller = pygame.transform.scale(piller_img, (50, 400))

piller2 = pygame.transform.rotate(piller, 180)

flap_sfx = pygame.mixer.Sound("flap.wav")

bird_img = pygame.image.load(os.path.join("Bird.png"))
bird = pygame.transform.scale(bird_img, (45, 40))

start_screen_bird = pygame.transform.scale(bird_img, (140, 115))

background_image = pygame.image.load("background.png").convert()


def main():

    run = True
    start_screen = True

    x = 100
    y = 100

    velocity = 0
    acceleration = 0.3

    p_velocity = 1.35
    
    p_x = 250

    p_x2 = p_x + 160

    clock = pygame.time.Clock()

    p_y1 = -200

    p_y3 = -100
    
    point = 0

    passed_pillar = False
    collision = False

    while run:

        bird2 = pygame.transform.rotate(bird, -velocity * 3)

        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        win.fill(BLACK)
        win.blit(background_image, (-235,-235))

        if start_screen:
            win.blit(start_screen_bird, ((win_width // 2)-55, 150))
            text = font2.render("Press Space to start", True, WHITE)
            win.blit(text, (40, win_height // 2))
            pygame.display.update()

            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                start_screen = False

        else:
            sq = pygame.Rect(x, y, 45, 40)

            win.blit(bird2, (x, y))

            y += velocity
            velocity += acceleration

            p_y4 = p_y3 + 550

            p_y2 = p_y1 + 550

            if y >= (win_height - 20):
                velocity = -velocity + 2

            piller_1 = pygame.Rect(p_x, p_y1, 50, 400)
            piller_2 = pygame.Rect(p_x, p_y2, 50, 400)

            piller_3 = pygame.Rect(p_x2, p_y3, 50, 400)
            piller_4 = pygame.Rect(p_x2, p_y4, 50, 400)

            win.blit(piller, (p_x, p_y1))
            win.blit(piller2, (p_x, p_y2))

            p_x = p_x - p_velocity


            win.blit(piller, (p_x2, p_y3))
            win.blit(piller2, (p_x2, p_y4))

            p_x2 -= p_velocity

            if p_x <= 0:
                passed_pillar = False
                p_x = 350
                p_y1 = random.randint(-200, 0)

            if p_x2 <= 0:
                passed_pillar = False
                p_x2 = p_x + 160
                p_y3 = random.randint(-300, -100)

            if p_x <= 100 and not passed_pillar:
                passed_pillar = True
                point += 1

            if p_x2 <= 100 and not passed_pillar:
                passed_pillar = True
                point += 1

            key = pygame.key.get_pressed()

            if key[pygame.K_SPACE]:
                flap_sfx.play()
                velocity = -5

            if sq.colliderect(piller_1) or sq.colliderect(piller_2) or sq.colliderect(piller_3) or sq.colliderect(piller_4):
                collision = True

            text = font.render(f"{point}", True, WHITE)
            win.blit(text, ((win_width // 2), 50))

            credit = font3.render("Made by Aashutosh", True, (170, 170, 170))
            win.blit(credit, (win_width - 200, win_height - 64))

            if collision == True:
                win.blit(background_image, (-235, -235))
                text = font.render(f"Score : {point}", True, WHITE)
                text2 = font.render(f"You Died!", True, WHITE)
                win.blit(text2, (70, 150))
                win.blit(text, (70, 300))
                pygame.display.update()
                sleep(3)
                run = False
            

            pygame.display.update()

if __name__ == "__main__":
    main()