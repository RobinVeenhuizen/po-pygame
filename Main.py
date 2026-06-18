import pygame
import sys

pygame.init()
BREEDTE, HOOGTE = 800, 600
scherm = pygame.display.set_mode((BREEDTE, HOOGTE))
pygame.display.set_caption("Horizontale Beweging Prototype")
klok = pygame.time.Clock()

speler_breedte = 50
speler_hoogte = 50

speler_x = (BREEDTE // 2) - (speler_breedte // 2)
speler_y = HOOGTE - 100
speler_snelheid = 7

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    toetsen = pygame.key.get_pressed()
    
    if toetsen[pygame.K_LEFT] or toetsen[pygame.K_a]:
        speler_x -= speler_snelheid
    if toetsen[pygame.K_RIGHT] or toetsen[pygame.K_d]:
        speler_x += speler_snelheid

    if speler_x < 0:
        speler_x = 0
    if speler_x > BREEDTE - speler_breedte:
        speler_x = BREEDTE - speler_breedte

    scherm.fill((30, 30, 30))
   
    pygame.draw.rect(scherm, (0, 255, 100), (speler_x, speler_y, speler_breedte, speler_hoogte))

    pygame.display.flip()
    klok.tick(60)