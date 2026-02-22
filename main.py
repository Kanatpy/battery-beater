import pygame
import sys
import os
from random import randint, choice

# --- PYINSTALLER PATH FIX ---
def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Battery Beater")

# --- ICON FIX ---
# Load the icon using the resource_path and set it as the window icon
game_icon = pygame.image.load(resource_path("graphics/icon.png"))
pygame.display.set_icon(game_icon)

clock = pygame.time.Clock()

# --- FONT FIX ---
font = pygame.font.SysFont(None, 40) 

beatpozy = 100
beatpozx = 200
lost = False
score = 0
x = 5 

# Asset loading with resource_path wrapper
hit_sound1 = pygame.mixer.Sound(resource_path("sound/high.mp3"))
hit_sound2 = pygame.mixer.Sound(resource_path("sound/middle.mp3"))
hit_sound3 = pygame.mixer.Sound(resource_path("sound/low.mp3"))
fail = pygame.mixer.Sound(resource_path("sound/fail.mp3"))

beat = pygame.image.load(resource_path("graphics/Beat.png")).convert_alpha() 
beat = pygame.transform.scale(beat, (400, 400))
frame = pygame.image.load(resource_path("graphics/Frame.png")).convert_alpha()
frame = pygame.transform.scale(frame, (400, 400))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: # Only Left Click
                if not lost:
                    if 390 < beatpozy < 425:
                        beatpozy = 100
                        score += 1
                        x = randint(5, 7)
                        choice([hit_sound1, hit_sound2, hit_sound3]).play()
                    else:
                        fail.play()
                        lost = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not lost:
                    if 390 < beatpozy < 425:
                        beatpozy = 100
                        score += 1
                        x = randint(5, 7)
                        choice([hit_sound1, hit_sound2, hit_sound3]).play()
                    else:
                        fail.play()
                        lost = True

            if event.key == pygame.K_r and lost:
                    beatpozy = 100
                    score = 0
                    x = 5
                    lost = False

    if not lost:
        beatpozy += x
        if beatpozy > 425:
            fail.play()
            lost = True

    screen.fill((0, 0, 0))
    screen.blit(beat, (beatpozx, beatpozy)) 
    screen.blit(frame, (200, 100)) 
    
    score_txt = font.render(f"Score: {str(score)}", True, (255, 255, 255))
    screen.blit(score_txt, (10, 10))

    if lost:
        text_surface = font.render("YOU LOST! press r Restart", True, (255, 255, 255))
        screen.blit(text_surface, (240, 250))
    
    pygame.display.flip()
    clock.tick(60)
