import character_100
import pygame
import os
import sys
import inventory_100

def start_game():
    pygame.init()
     
    # WINDOW
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Pirate Adventure")
     
    font = pygame.font.Font(None, 32)
    clock = pygame.time.Clock()
 
pygame.init()
 
# WINDOW
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pirate Adventure")
 
font = pygame.font.Font(None, 32)
clock = pygame.time.Clock()
 
# IMAGES
image_folder = os.path.join(os.path.dirname(__file__), "images")
 
 
def load_image(name, size=(800, 600), alpha=False):
    try:
        image = pygame.image.load(
            os.path.join(image_folder, name)
        )
 
        image = image.convert_alpha() if alpha else image.convert()
        return pygame.transform.scale(image, size)
 
    except pygame.error as e:
        print("Image error:", name, e)
        image = pygame.Surface(size)
        image.fill((30, 50, 30))
        return image
 
 
island = load_image("island.png")
forest = load_image("forest.png")
wilderness = load_image("wilderness.png")
pirate = load_image("pirate.png", (150, 200), True)
 
# GAME VARIABLES
area = "pirate"
state = "dialogue"
 
line_index = 0
branch_index = 0
 
selected_branch = []
selected_choice = ""
 
running = True
 
text_box = pygame.Rect(0, 370, 800, 230)
 
white = (255, 255, 255)
gold = (255, 215, 0)
 
# DIALOGUE
dialogues = {
    "pirate": [
        "WHAT ARE YOU DOING HERE SWASHBUCKLER!?!?!",
        "Whats that? You're looking for treasure?",
        "Well I guess I can let you join......",
        "BUT YOU MUST PROVE YOURSELF WORTHY.....",
        "Find me a weapon and I'll let you join our crew!"
    ],
 
    "forest": [
        "You find yourself in front of a forest entrance.",
        "You have no idea whats inside...."
    ],
 
    "wilderness": [
        "You have entered inside the forest.",
        "It is dark, cold and empty except for the trees.",
        "You have no idea what sort of things are here."
    ]
}
 
# CHOICES
choices = {
    "pirate": [
        "1: I can get you a weapon",
        "2: Why?",
        "3: I don't know where to get a weapon"
    ],
 
    "forest": [
        "1: Go in further",
        "2: Have a look around the entrance",
        "3: Look at current objective",
        "4: Check inventory",
        "5: Go back"
    ],
 
    "wilderness": [
        "1: Look around",
        "2: Turn back",
        "3: Check inventory"
    ]
}
 
# RESPONSES
responses = {
    "pirate": {
        "1": [
            "THATS THE SPIRIT!",
            "Go check anywhere you can!",
            "BE QUICK!!!"
        ],
        "2": [
            "DONT YOU ARGUE AGAIN!!!!",
            "IF YOU WANT TO JOIN THEN GO FIND ME A WEAPON!!"
        ],
        "3": [
            "Not my problem.....",
            "If you want to join...then go get a weapon." 
        ]
    },

    "pirate_return": {
        "1": [
                    "YOU HAVEN'T GOT A WEAPON!",
                    "GO BACK INTO THE FOREST AND FIND ONE!"
                ],
        "2": [
                    "EXCELLENT! YOU HAVE FOUND A WEAPON!",
                    "WELCOME ABOARD MY CREW!....",
                    "urm......",
                    "whats your name exactly....??" ]
    },

    "forest": {
        "1": [
            "You decide to go in further....."
        ],
        "2": [
            "You look around the entrance.....",
            "You find a sword!",
            "(Sword goes into your equipment)"
        ],
        "2_already": [
            "You look around the entrance.....",
            "You have already picked up the sword!"
        ],
        "3": [
            "CURRENT OBJECTIVE:",
            "Find a weapon for the captain."
        ],
        "5": [
            "You decide to return to the captain."
        ]
    },
 
    "wilderness": {
        "1": [
            "You look around the wilderness.",
            "There is not much to see."
        ],
        "2": [
            "You decide to turn back.",
            "You return to the forest entrance."
        ]
    }
}
 
 
# DRAW TEXT
def draw_text(message, x=30, y=470):
    words = message.split()
    lines = []
    current_line = ""
 
    for word in words:
        test = current_line + word + " "
 
        if font.size(test)[0] > 740:
            lines.append(current_line)
            current_line = word + " "
        else:
            current_line = test
 
    if current_line:
        lines.append(current_line)
 
    for line in lines:
        text = font.render(line, True, white)
        screen.blit(text, (x, y))
        y += 35
 
 
# INVENTORY
def get_inventory():
    lines = ["YOUR INVENTORY:"]
 
    if inventory_100.inventory:
        for item, quantity in inventory_100.inventory.items():
            lines.append(f"{item}: {quantity}")
    else:
        lines.append("Your inventory is empty!")
 
    return lines
 
 
# START A RESPONSE
def start_response(choice, response):
    global selected_branch, selected_choice
    global branch_index, state
 
    selected_choice = choice
    selected_branch = response
    branch_index = 0
    state = "response"
 
 
# GET BACKGROUND
def get_background():
    if area == "pirate":
        return island
    elif area == "forest":
        return forest
    else:
        return wilderness
 
 
# MAIN GAME LOOP
while running:
 
    for event in pygame.event.get():
 
        if event.type == pygame.QUIT:
            running = False
 
        elif event.type == pygame.KEYDOWN:
 
            if event.key == pygame.K_ESCAPE:
                running = False
 
            # DIALOGUE
            elif state == "dialogue":
 
                if event.key == pygame.K_RETURN:
                    line_index += 1
 
                    if line_index >= len(dialogues[area]):
                        state = "choice"
 
            # CHOICES
            elif state == "choice":
 
                key = event.unicode
 
                if key in choices[area][0][:1] or key in ["1", "2", "3", "4", "5"]:
 
                    if key not in ["1", "2", "3", "4", "5"]:
                        continue
 
                    if area == "pirate" and key in responses["pirate"]:
                        start_response(key, responses["pirate"][key])
 
                    elif area == "forest":
 
                        if key == "1":
                            start_response(key, responses["forest"]["1"])
 
                        elif key == "2":
 
                            if "Sword" not in inventory_100.inventory:
                                inventory_100.inventory["Sword"] = 1
                                start_response("2", responses["forest"]["2"])
                                print("Sword added to inventory!")
 
                            else:
                                start_response("2", responses["forest"]["2_already"])
                                print("Sword already collected!")
 
                        elif key == "3":
                            start_response(key, responses["forest"]["3"])
 
                        elif key == "4":
                            start_response(key, get_inventory())
 
                        elif key == "5":
                            start_response(key, responses["forest"]["5"])
 
                    elif area == "wilderness":
 
                        if key in ["1", "2"]:
                            start_response(key, responses["wilderness"][key])
 
                        elif key == "3":
                            start_response(key, get_inventory())
 
           
            # RESPONSES
            elif state == "response":

                if event.key == pygame.K_RETURN:
                    branch_index += 1

                    if branch_index >= len(selected_branch):

                        # PIRATE RESPONSES
                        if area == "pirate":

                            if selected_choice == "4":
                                area = "forest"
                                state = "choice"
                                print("Sent back to forest.")

                            elif selected_choice == "5":
                                state = "choice"
                                print("Welcome aboard!")

                            else:
                                area = "forest"
                                state = "dialogue"
                                line_index = 0

                        # FOREST RESPONSES
                        elif area == "forest":

                            if selected_choice == "1":
                                state = "deeper"

                            elif selected_choice == "5":
                                area = "pirate"

                                if "Sword" not in inventory_100.inventory:
                                    selected_choice = "4"
                                    selected_branch = responses["pirate_return"]["1"]
                                else:
                                    selected_choice = "5"
                                    selected_branch = responses["pirate_return"]["2"]

                                branch_index = 0
                                state = "response"

                                print("Returned to captain.")

                            else:
                                state = "choice"

                        # WILDERNESS RESPONSES
                        elif area == "wilderness":

                            if selected_choice == "2":
                                area = "forest"
                                state = "choice"
                                print("Returned to forest entrance.")

                            else:
                                state = "choice"

 
            # ENTER WILDERNESS
            elif state == "deeper":
 
                if event.key == pygame.K_RETURN:
                    area = "wilderness"
                    state = "dialogue"
                    line_index = 0
 
 
    # DRAW BACKGROUND
    screen.blit(get_background(), (0, 0))
 
    # DRAW PIRATE
    if area == "pirate":
        screen.blit(pirate, (325, 140))
 
    # DRAW TEXT BOX
    pygame.draw.rect(screen, (120, 30, 30), text_box)
 
    # DISPLAY DIALOGUE
    if state == "dialogue":
        draw_text(dialogues[area][line_index])
 
    # DISPLAY CHOICES
    elif state == "choice":
 
        draw_text("Select a choice (Press the number):", 30, 390)
 
        for i, choice in enumerate(choices[area]):
            text = font.render(choice, True, white)
            screen.blit(text, (30, 425 + i * 35))
 
    # DISPLAY RESPONSES
    elif state == "response":
 
        if branch_index < len(selected_branch):
            draw_text(selected_branch[branch_index])
 
    # DISPLAY DEEPER FOREST MESSAGE
    elif state == "deeper":
        draw_text("You venture further into the forest...")
        draw_text("Press ENTER to continue.", 30, 520)
 
    pygame.display.flip()
    clock.tick(60)
 
 
pygame.quit()
sys.exit()