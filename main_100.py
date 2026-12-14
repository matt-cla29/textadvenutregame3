
import pygame
import sys
import os

# INITIALISE PYGAME
pygame.init()
pygame.font.init()

# WINDOW - FULLSCREEN
screen = pygame.display.set_mode(
    (800, 600),
    pygame.FULLSCREEN | pygame.SCALED
)

pygame.display.set_caption("Pirate Adventure")

# FONT AND CLOCK
font = pygame.font.Font(None, 32)
clock = pygame.time.Clock()

# FONTS
button_font = pygame.font.Font(None, 45)
title_font = pygame.font.Font(None, 65)
text_font = pygame.font.Font(None, 35)

# IMAGE FOLDER
image_folder = os.path.join(os.path.dirname(__file__), "images")

# LOAD BACKGROUND
island = pygame.image.load(
    os.path.join(image_folder, "menu.png")
).convert()

def scale_background(image):
    width, height = image.get_size()
    scale = max(800 / width, 600 / height)

    new_width = int(width * scale)
    new_height = int(height * scale)

    image = pygame.transform.smoothscale(
        image, (new_width, new_height)
    )

    x = (new_width - 800) // 2
    y = (new_height - 600) // 2

    return image.subsurface((x, y, 800, 600))

background = scale_background(island)

# LOAD LOGO
logo = pygame.image.load(
    os.path.join(image_folder, "logo.png")
).convert_alpha()

logo = pygame.transform.smoothscale(logo, (550, 310))

# BUTTONS
start_button = pygame.Rect(300, 350, 200, 60)
control_button = pygame.Rect(300, 430, 200, 60)
close_button = pygame.Rect(300, 510, 200, 60)

back_button = pygame.Rect(300, 490, 200, 60)

# GAME STATES
page = "menu"
launch_game = False

# MAIN LOOP
while True:

    mouse_pos = pygame.mouse.get_pos()

    screen.blit(background, (0, 0))

    # CREDIT - BOTTOM RIGHT ON ALL PAGES
    credit = text_font.render("@ matthew clark", True, (255, 255, 255))

    screen.blit(
        credit,
        credit.get_rect(bottomright=(780, 585))
    )

    # =========================
    # MAIN MENU
    # =========================

    if page == "menu":

        screen.blit(logo, (125, 5))

        # START BUTTON
        colour = (70, 180, 70) if start_button.collidepoint(mouse_pos) else (30, 120, 40)
        pygame.draw.rect(screen, colour, start_button, border_radius=12)

        text = button_font.render("START", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=start_button.center))

        # CONTROLS BUTTON
        colour = (173, 216, 230) if control_button.collidepoint(mouse_pos) else (0, 0, 139)
        pygame.draw.rect(screen, colour, control_button, border_radius=12)

        text = button_font.render("CONTROLS", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=control_button.center))

        # CLOSE BUTTON
        colour = (200, 60, 60) if close_button.collidepoint(mouse_pos) else (130, 30, 30)
        pygame.draw.rect(screen, colour, close_button, border_radius=12)

        text = button_font.render("CLOSE", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=close_button.center))



       # =========================
    # CONTROLS PAGE
    # =========================

    elif page == "controls":

        # HEADING
        title = title_font.render("GAME CONTROLS", True, (0, 0, 0))
        screen.blit(title, title.get_rect(center=(400, 130)))

        # CONTROL INFORMATION
        controls = [
            "1. Press ENTER to move through dialogue.",
            "2. Press a NUMBER to select a choice.",
            "3. Read the dialogue carefully.",
            "4. Choose your responses to progress.",
            "5. Use LEFT or RIGHT to avoid rocks."
        ]

        y = 230

        for line in controls:
            text = text_font.render(line, True, (0, 0, 0))
            screen.blit(text, text.get_rect(center=(400, y)))
            y += 55

        # BACK BUTTON
        colour = (173, 216, 230) if back_button.collidepoint(mouse_pos) else (0, 0, 139)

        pygame.draw.rect(screen, colour, back_button, border_radius=12)

        text = button_font.render("BACK", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=back_button.center))

        # CREDIT - BOTTOM RIGHT
        credit = text_font.render("@ matthew clark", True, (255, 255, 255))

        screen.blit(
            credit,
            credit.get_rect(bottomright=(780, 585))
        )


    # =========================
    # EVENTS
    # =========================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if page == "menu":

                if start_button.collidepoint(event.pos):
                    launch_game = True
                    pygame.quit()
                    break

                elif control_button.collidepoint(event.pos):
                    page = "controls"

                elif close_button.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()

            elif page == "controls":

                if back_button.collidepoint(event.pos):
                    page = "menu"

    if launch_game:
        break

    pygame.display.flip()
    clock.tick(60)

# START THE ACTUAL GAME
if launch_game:
    import game_100
