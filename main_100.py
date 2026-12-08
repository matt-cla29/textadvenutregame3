import pygame
import sys
import game_100

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pirate Adventure")

clock = pygame.time.Clock()

title_font = pygame.font.Font(None, 75)
button_font = pygame.font.Font(None, 50)

start_button = pygame.Rect(300, 300, 200, 70)

menu = True

while menu:

    screen.fill((30, 50, 70))

    # GAME TITLE
    title = title_font.render("PIRATE ADVENTURE", True, (255, 255, 255))
    screen.blit(title, (400 - title.get_width() // 2, 100))

    # START BUTTON
    mouse_pos = pygame.mouse.get_pos()

    if start_button.collidepoint(mouse_pos):
        colour = (80, 180, 80)
    else:
        colour = (40, 120, 60)

    pygame.draw.rect(screen, colour, start_button, border_radius=12)

    start_text = button_font.render("START", True, (255, 255, 255))

    screen.blit(start_text, (
        start_button.centerx - start_text.get_width() // 2,
        start_button.centery - start_text.get_height() // 2
    ))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if start_button.collidepoint(event.pos):
                menu = False

    pygame.display.flip()
    clock.tick(60)

# START THE ACTUAL GAME
game_100.start_game()