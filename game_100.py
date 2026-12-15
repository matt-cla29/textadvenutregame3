import character_100
import pygame
import os
import sys
import inventory_100
 
player_name = ""
 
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
boat = load_image("boat.png", (800, 600), True)
pirate = load_image("pirate.png", (150, 200), True)
Lrocks = load_image("Lcave.png", (800, 600), True)
Rrocks = load_image("Rcave.png", (800, 600), True)
defeat = load_image("lose.png", (800, 400))
cave = load_image("cave.png", (800, 600), True)
inside_cave = load_image("INSIDEcave.png", (800, 600), True)
locked_chest = load_image("LOCKEDchest.png", (800, 600), True)
open_chest = load_image("OPENchest.png", (800, 600), True)
 
 
# GAME VARIABLES
area = "pirate"
state = "dialogue"
 
line_index = 0
branch_index = 0
 
selected_branch = []
selected_choice = ""
 
# Remembers which boat screen the player came from
return_area = "boat"
 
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
 
    "journey_continues": [
        "Welcome aboard, well done on finding that weapon",
        "well...i guess a deal is a deal, you can join our crew now.",
        "BUT BE WARNED!!!, the sea is not safe you know...",
        "but as long as we follow me map we should be safe",
        "WELCOME......on me ship!"
    ],
 
    "captain_on_boat": [
        "Welcome aboard, ready to start sailing?",
        "we have a long journey ahead of us.."
    ],
 
    "forest": [
        "You find yourself in front of a forest entrance.",
        "You have no idea whats inside...."
    ],
 
    "wilderness": [
        "You have entered inside the forest.",
        "It is dark, cold and empty except for the trees.",
        "You have no idea what sort of things are here."
    ],
 
    "sailing_lines": [
        "BRILLIANT!!!!",
        "you might need to help me however....",
        "i need you to tell me which direction i need to go to avoid the rocks",
        "if we succeed, the cave with the treasure should be right in front of us!!"
    ],
 
    "cave_no_map": [
        "i have entered the cave",
        "its seems long and too deep",
        "the captain mentioned he had a map",
        "i should go see if its on the ship"
    ],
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
    ],
 
    "boat": [
        "1: look around",
        "2: check inventory",
        "3: talk to the captain",
        "4: check mission"
    ],
 
    "boat_items": [
        "1: bucket",
        "2: old pistol",
        "3: map"
    ],
 
    "ship_return": [
        "1: look around",
        "2: check inventory",
        "3: go back to the cave entrance",
        "4: check mission"
    ],
 
    "inside_cave": [
        "1: Look for treasure",
        "2: Check inventory",
        "3: Leave the cave"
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
 
    "boat": {
        "1": [
            "you look around the boat",
            "you find a bucket, a old pistol, and a map attached to the wall"
        ],
 
        "2": [
            "you check your inventory",
            "you have a sword in your inventory"
        ],
 
        "3": [
            "you decide to go and talk to the captain.."
        ],
 
        "4": [
            "you check the mission",
            "go talk to the captain"
        ]
    },
 
    "boat_items": {
        "1": [
            "you pick up the bucket",
            "(bucket goes into your equipment)"
        ],
 
        "2": [
            "you pick up the old pistol",
            "(old pistol goes into your equipment)"
        ],
 
        "3": [
            "you pick up the map",
            "(map goes into your equipment)"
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
            "whats your name exactly....??"
        ],
 
        "3": [
            "is that a bone?....",
            "how is that a weapon?....",
            "go back and find a real weapon!"
        ]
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
            "There is a bone on the ground.",
            "(Bone goes into your equipment)"
        ],
 
        "1_already": [
            "You look around the wilderness.",
            "You have already picked up the bone!"
        ],
 
        "2": [
            "You decide to turn back.",
            "You return to the forest entrance."
        ]
    },
 
    "ship_return": {
        "4": [
            "CURRENT OBJECTIVE:",
            "Find a map on the ship to find the treasure."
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
 
 
def draw_naming_character():
 
    pygame.draw.rect(screen, (120, 30, 30), text_box)
    draw_text("Enter your character's name (Press ENTER to confirm):", 30, 390)
 
    pygame.draw.rect(screen, (255, 255, 255), (30, 430, 740, 40))
 
    name_text = font.render(player_name, True, (0, 0, 0))
    screen.blit(name_text, (35, 435))
 
    draw_text("Press ENTER to confirm your name.", 30, 520)
 
 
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
 
    elif area == "boat":
        return boat
 
    elif area == "wilderness":
        return wilderness
 
    elif area == "boat_items":
        return boat
 
    elif area == "ship_return":
        return boat
 
    elif area == "inside_cave":
        return inside_cave
 
    elif area == "cave":
        return cave
 
    elif area == "cave_no_map":
        return cave

    elif area == "chest":
        return locked_chest
 
    else:
        return island
 
 
# START GAME OVER
def restart_game():
    global area, state, line_index, branch_index
    global selected_branch, selected_choice, player_name
    global return_area
 
    area = "pirate"
    state = "dialogue"
 
    line_index = 0
    branch_index = 0
 
    selected_branch = []
    selected_choice = ""
 
    player_name = ""
    return_area = "boat"
 
    # Reset inventory
    inventory_100.inventory.clear()
 
    # Reset character name
    character_100.main_character["name"] = ""
 
 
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
 
                if key in ["1", "2", "3", "4", "5"]:
 
                    # PIRATE CHOICES
                    if area == "pirate" and key in responses["pirate"]:
                        start_response(key, responses["pirate"][key])
 
                    # FOREST CHOICES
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
 
                    # WILDERNESS CHOICES
                    elif area == "wilderness":
 
                        if key == "2":
                            start_response(key, responses["wilderness"][key])
 
                        elif key == "1":
 
                            if "bone" not in inventory_100.inventory:
                                inventory_100.inventory["bone"] = 1
                                start_response("1", responses["wilderness"]["1"])
                                print("Bone added to inventory!")
                            else:
                                start_response("1", responses["wilderness"]["1_already"])
                                print("Bone already collected!")
 
                        elif key == "3":
                            start_response(key, get_inventory())
 
                    # BOAT CHOICES
                    elif area == "boat":
 
                        if key == "1":
                            start_response(key, responses["boat"]["1"])
 
                        elif key == "2":
                            start_response(key, get_inventory())
 
                        elif key == "3":
                            start_response(key, [
                                f"Welcome aboard, {character_100.main_character['name']}!"
                            ])
 
                        elif key == "4":
                            start_response(key, responses["boat"]["4"])
 
                    # BOAT ITEMS CHOICES
                    elif area == "boat_items":
 
                        if key == "1":
 
                            if "Bucket" not in inventory_100.inventory:
                                inventory_100.inventory["Bucket"] = 1
                                start_response("1", responses["boat_items"]["1"])
                            else:
                                start_response("1", ["You already have the bucket!"])
 
                        elif key == "2":
 
                            if "Old Pistol" not in inventory_100.inventory:
                                inventory_100.inventory["Old Pistol"] = 1
                                start_response("2", responses["boat_items"]["2"])
                            else:
                                start_response("2", ["You already have the old pistol!"])
 
                        elif key == "3":
 
                            if "Map" not in inventory_100.inventory:
                                inventory_100.inventory["Map"] = 1
                                start_response("3", responses["boat_items"]["3"])
                            else:
                                start_response("3", ["You already have the map!"])
 
                    # SHIP RETURN CHOICES
                    elif area == "ship_return":
 
                        if key == "1":
                            start_response(key, responses["boat"]["1"])
 
                        elif key == "2":
                            start_response(key, get_inventory())
 
                        elif key == "3":
                            area = "cave"
                            state = "cave_entrance"
 
                        elif key == "4":
                            start_response(key, responses["ship_return"]["4"])
 
                    # INSIDE CAVE CHOICES
                    elif area == "inside_cave":
 
                        if key == "2":
                            start_response(key, get_inventory())
 
                        elif key == "3":
                            area = "cave"
                            state = "cave_entrance"
 
                        elif key == "1":
                            start_response(key, [
                                "You look around the cave for treasure.",
                                "you discover a locked treasure chest"
                            ])
 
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
                                state = "naming"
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
 
                                elif "bone" in inventory_100.inventory and "Sword" not in inventory_100.inventory:
                                    selected_choice = "3"
                                    selected_branch = responses["pirate_return"]["3"]
 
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
 
                        # BOAT RESPONSES
                        elif area == "boat":
 
                            if selected_choice == "1":
                                return_area = "boat"
                                area = "boat_items"
                                state = "choice"
 
                            elif selected_choice == "3":
                                state = "start_ship"
 
                            else:
                                state = "choice"
 
                        # SHIP RETURN RESPONSES
                        elif area == "ship_return":
 
                            if selected_choice == "1":
                                return_area = "ship_return"
                                area = "boat_items"
                                state = "choice"
 
                            else:
                                state = "choice"
 
                        # BOAT ITEMS RESPONSES
                        elif area == "boat_items":
                            area = return_area
                            state = "choice"
                            return_area = "boat"
                            print("Returned to boat choices.")

                        # INSIDE CAVE RESPONSES
                        elif area == "inside_cave":

                            if selected_choice == "1":
                                area = "chest"
                                state = "chest"

                            else:
                                state = "choice"
 
 
            # ENTER WILDERNESS
            elif state == "deeper":
 
                if event.key == pygame.K_RETURN:
                    area = "wilderness"
                    state = "dialogue"
                    line_index = 0
 
            # CAVE WITHOUT MAP
            elif state == "cave_no_map":
 
                if event.key == pygame.K_RETURN:
                    line_index += 1
 
                    if line_index >= len(dialogues["cave_no_map"]):
                        area = "ship_return"
                        state = "choice"
                        line_index = 0
 
            # ENTER CHARACTER NAME
            elif state == "naming":
 
                if event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
 
                elif event.key == pygame.K_RETURN:
 
                    if player_name.strip():
                        character_100.main_character["name"] = player_name.strip()
                        state = "confirm_name"
 
                else:
 
                    if event.unicode.isprintable() and len(player_name) < 20:
                        player_name += event.unicode
 
            # CONFIRM CHARACTER NAME
            elif state == "confirm_name":
 
                if event.unicode.lower() == "y":
                    state = "journey_continues"
                    line_index = 0
 
                elif event.unicode.lower() == "n":
                    state = "naming"
                    player_name = ""
 
            # CONFIRM SHIP START JOURNEY
            elif state == "start_ship":
 
                if event.unicode.lower() == "y":
                    state = "sailing"
                    line_index = 0
 
                elif event.unicode.lower() == "n":
                    state = "choice"
 
            # CONTINUE JOURNEY
            elif state == "journey_continues":
 
                if event.key == pygame.K_RETURN:
                    line_index += 1
 
                    if line_index >= len(dialogues["journey_continues"]):
                        area = "boat"
                        state = "choice"
                        line_index = 0
                        print("Journey continues on the boat.")
 
            # CONTINUE SAILING
            elif state == "sailing":
 
                if event.key == pygame.K_RETURN:
                    line_index += 1
 
                    if line_index >= len(dialogues["sailing_lines"]):
                        line_index = 0
                        state = "sailing_left"
 
            # ROCK 1 - LROCK (RIGHT SURVIVES)
            elif state == "sailing_left":
 
                if event.key == pygame.K_RIGHT:
                    state = "sailing_right"
 
                elif event.key == pygame.K_LEFT:
                    state = "defeat"
 
            # ROCK 2 - RROCK (LEFT SURVIVES)
            elif state == "sailing_right":
 
                if event.key == pygame.K_LEFT:
                    state = "sailing_left2"
 
                elif event.key == pygame.K_RIGHT:
                    state = "defeat"
 
            # ROCK 3 - LROCK (RIGHT SURVIVES)
            elif state == "sailing_left2":
 
                if event.key == pygame.K_RIGHT:
                    state = "sailing_right2"
 
                elif event.key == pygame.K_LEFT:
                    state = "defeat"
 
            # ROCK 4 - RROCK (LEFT SURVIVES)
            elif state == "sailing_right2":
 
                if event.key == pygame.K_LEFT:
                    area = "cave"
                    state = "cave_entrance"
 
                elif event.key == pygame.K_RIGHT:
                    state = "defeat"
 
            # RESTART AFTER DEFEAT
            elif state == "defeat":
 
                if event.key == pygame.K_RETURN:
                    restart_game()
 
            # OUTSIDE THE CAVE
            elif state == "cave_entrance":
 
                if event.key == pygame.K_RETURN:
 
                    # CHECK IF PLAYER HAS THE MAP
                    if "Map" in inventory_100.inventory:
                        area = "inside_cave"
                        state = "choice"
 
                    else:
                        area = "cave_no_map"
                        state = "cave_no_map"
                        line_index = 0
 
            # CHEST
            elif state == "chest":

                if event.key == pygame.K_SPACE:

                    if "Old Pistol" in inventory_100.inventory:
                        state = "won"

                    else:
                        state = "chest_no_gun"

            # NO GUN - RETURN TO SHIP
            elif state == "chest_no_gun":

                if event.key == pygame.K_RETURN:
                    area = "ship_return"
                    state = "choice"
 
    # DRAW BACKGROUND
    screen.blit(get_background(), (0, 0))
 
    # DRAW PIRATE
    if area == "pirate" or (
        area == "boat" and (
            (state == "response" and selected_choice == "3")
            or state == "start_ship"
            or state == "sailing"
        )
    ):
        screen.blit(pirate, (325, 140))
 
    # DRAW SAILING IMAGES
    if state == "sailing_left" or state == "sailing_left2":
        screen.blit(Lrocks, (0, 0))
 
    elif state == "sailing_right" or state == "sailing_right2":
        screen.blit(Rrocks, (0, 0))
 
    elif state == "defeat":
        screen.blit(defeat, (0, 0))

    # DRAW OPEN CHEST
    if state == "won":
        screen.blit(open_chest, (0, 0))
 
    # DRAW CAVE ENTRANCE
    elif state == "cave_entrance":
        screen.blit(cave, (0, 0))
 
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
 
    # DISPLAY NAMING BOX
    elif state == "naming":
        draw_naming_character()
 
    # DISPLAY CHARACTER NAME
    elif state == "named":
        draw_text(
            f"You are called, {character_100.main_character['name']}!",
            30, 390
        )
        draw_text("Press ENTER to continue.", 30, 520)
 
    # DISPLAY NAME CONFIRMATION
    elif state == "confirm_name":
        draw_text(
            f"Are you sure you want to be called {character_100.main_character['name']}? (Y/N)",
            30, 390
        )
        draw_text("Press Y to confirm or N to change your name.", 30, 520)
 
    # DISPLAY JOURNEY CONTINUES
    elif state == "journey_continues":
 
        if line_index == 0:
            draw_text(
                f"Welcome aboard, {character_100.main_character['name']}! "
                f"{dialogues['journey_continues'][0]}",
                30, 390
            )
 
        else:
            draw_text(
                dialogues["journey_continues"][line_index],
                30, 390
            )
 
        draw_text("Press ENTER to continue.", 30, 520)
 
    # DISPLAY SAILING CHOICE
    elif state == "start_ship":
 
        draw_text(
            f"Are you ready to start sailing, {character_100.main_character['name']}?",
            30, 410
        )
 
        draw_text(
            "Press Y for YES or N for NO.",
            30, 470
        )
 
    elif state == "sailing":
 
        draw_text(
            dialogues["sailing_lines"][line_index],
            30, 410
        )
 
        draw_text(
            "Press ENTER to continue.",
            30, 520
        )
 
    elif state == "sailing_left":
        draw_text("ROCKS AHEAD! Press RIGHT to avoid them.", 30, 410)
 
    elif state == "sailing_right":
        draw_text("ROCKS AHEAD! Press LEFT to avoid them.", 30, 410)
 
    elif state == "sailing_left2":
        draw_text("ANOTHER ROCK! Press RIGHT to avoid it.", 30, 410)
 
    elif state == "sailing_right2":
        draw_text("FINAL ROCK! Press LEFT to avoid it.", 30, 410)
 
    elif state == "defeat":
        draw_text("YOU CRASHED! GAME OVER!", 30, 410)
        draw_text("Press ENTER to start again.", 30, 470)
 
    # DISPLAY OUTSIDE OF THE CAVE
    elif state == "cave_entrance":
        draw_text("YOU MADE IT! YOU HAVE REACHED THE CAVE!", 30, 410)
        draw_text("Press ENTER to enter the cave.", 30, 470)
 
    # DISPLAY CAVE WITHOUT MAP
    elif state == "cave_no_map":
        draw_text(dialogues["cave_no_map"][line_index], 30, 410)
        draw_text("Press ENTER to continue.", 30, 520)

    # CHEST
    elif state == "chest":

        draw_text("YOU HAVE FOUND THE TREASURE CHEST!", 30, 400)

        if "Old Pistol" in inventory_100.inventory:
            draw_text("Press SPACE to shoot the lock!", 30, 470)

        else:
            draw_text("The chest is locked!", 30, 450)
            draw_text("Press SPACE to try opening it.", 30, 500)

    # NO GUN
    elif state == "chest_no_gun":

        draw_text("You don't have anything to open this chest!", 30, 400)
        draw_text("There might be something on the ship.", 30, 450)
        draw_text("Press ENTER to return to the ship.", 30, 510)
 
       # ENDING THE GAME
    elif state == "won":
        draw_text("BANG! YOU SHOT THE LOCK!", 30, 400)
        draw_text("THE CHEST IS NOW OPEN!", 30, 450)
        draw_text("CONGRATULATIONS! YOU HAVE WON!", True, gold)
        screen.blit(text, (30, 500))
 
    pygame.display.flip()
    clock.tick(60)
 
 
pygame.quit()
sys.exit()

