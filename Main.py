import pygame
import sys
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import random

pygame.init()
BREEDTE, HOOGTE = 800, 600
scherm = pygame.display.set_mode((BREEDTE, HOOGTE))
pygame.display.set_caption("Grafische prototype")
klok = pygame.time.Clock()

TILE_GROOTTE = 32

tile_rivier = pygame.image.load("tile_water.png").convert_alpha()
tile_rivier = pygame.transform.scale(tile_rivier, (TILE_GROOTTE, TILE_GROOTTE))

tile_gras = pygame.image.load("tile_gras.png").convert_alpha()
tile_gras = pygame.transform.scale(tile_gras, (TILE_GROOTTE, TILE_GROOTTE))

tile_kadeR = pygame.image.load("tile_kade_rechts.png").convert_alpha()
tile_kadeR = pygame.transform.scale(tile_kadeR, (TILE_GROOTTE, TILE_GROOTTE))

tile_kadeL = pygame.image.load("tile_kade_links.png").convert_alpha()
tile_kadeL = pygame.transform.scale(tile_kadeL, (TILE_GROOTTE, TILE_GROOTTE))

tile_textures = {
    0: tile_rivier,
    1: tile_gras,
    2: tile_kadeR,
    3: tile_kadeL
}

tile_map = [
    [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1],
    [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1],
    [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1],
    [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1],
    [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1],
    [1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]
]

while len(tile_map) * TILE_GROOTTE < HOOGTE:
    tile_map.append([1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1]) 

speler_breedte, speler_hoogte = 50, 50
speler_img = pygame.image.load("speler_2.png").convert_alpha()
speler_img = pygame.transform.scale(speler_img, (speler_breedte, speler_hoogte))
speler_img = pygame.transform.flip(speler_img, False, True)

speler_x = (BREEDTE // 2) - (speler_breedte // 2)
speler_y = HOOGTE - 100
speler_snelheid = 7

vijand_img = pygame.image.load("vijand_1.png").convert_alpha()
vijand_img = pygame.transform.scale(vijand_img, (50, 50))

class Vijand:
    def __init__(self):
        self.x = random.randint(100,700)
        self.y = random.randint(-200, -50)
        self.snelheid = random.randint(2, 6)

    def beweeg(self):
        self.y += self.snelheid
        if self.y > HOOGTE:
            self.y = random.randint(-200, -50)
            self.x = random.randint(100, 700)
            self.snelheid = random.randint(2, 6)

    def teken(self, scherm):
       vijand_rect = scherm.blit(vijand_img, (self.x, self.y))
       return vijand_rect
    
vijanden = [Vijand() for _ in range(4)]

pygame.font.init()
game_over_font = pygame.font.SysFont('Arial', 64)

start_tijd = pygame.time.get_ticks()
doel_tijd = 45000
timer_font = pygame.font.SysFont('Arial', 32)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    toetsen = pygame.key.get_pressed()

    verstreken_tijd = pygame.time.get_ticks() - start_tijd
    resterende_tijd = max(0, (doel_tijd - verstreken_tijd) // 1000)
    
    if toetsen[pygame.K_LEFT] or toetsen[pygame.K_a]:
        speler_x -= speler_snelheid
    if toetsen[pygame.K_RIGHT] or toetsen[pygame.K_d]:
        speler_x += speler_snelheid

    if speler_x < 64:
        speler_x = 64
    if speler_x > BREEDTE - speler_breedte - 64:
        speler_x = BREEDTE - speler_breedte - 64

    for rij_index, rij in enumerate(tile_map):
        for kolom_index, tile in enumerate(rij):
            if tile in tile_textures:
                tile_img = tile_textures[tile]
                scherm.blit(tile_img, (kolom_index * TILE_GROOTTE, rij_index * TILE_GROOTTE))
            
    speler_rect = pygame.Rect(speler_x, speler_y, speler_breedte, speler_hoogte)

    for vijand in vijanden:
        vijand.beweeg()
        vijand_rect = vijand.teken(scherm)

        if speler_rect.colliderect(vijand_rect):
            tekst_surface = game_over_font.render('Game Over', True, (255, 0, 0))
            scherm.blit(tekst_surface, (250, 300))
            pygame.display.flip()
            pygame.time.wait(5000)
            pygame.quit()
            sys.exit()

    if verstreken_tijd >= doel_tijd:
            win_surface = game_over_font.render('Gewonnen!', True, (0, 255, 0))
            scherm.blit(win_surface, (250, 300))
            pygame.display.flip()
            pygame.time.wait(5000)
            pygame.quit()
            sys.exit()
    
    scherm.blit(speler_img, (speler_x, speler_y))

    timer_surface = timer_font.render(f'Tijd: {resterende_tijd}', True, (0, 0, 0))
    scherm.blit(timer_surface, (675, 20))

    pygame.display.flip()
    klok.tick(60)