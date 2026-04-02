import pygame
import random
import time
from collections import deque
import os
import os
os.environ["SDL_AUDIODRIVER"] = "pulseaudio"
pygame.init()

# ---------------------------
# SAFE MIXER INIT
# ---------------------------
try:
    pygame.mixer.init()
    print("✅ Audio initialized")
except Exception as e:
    print("⚠️ Audio error:", e)

# ---------------------------
# FILE PATHS (SAME FOLDER)
# ---------------------------
music_path = "music.wav"   # Use WAV (important)
player_path = "player.png"
pillar_path = "pillar.png"

# ---------------------------
# MUSIC
# ---------------------------
import os

music_path = "/home/rishabh/Desktop/fixed.wav" # correct path

if os.path.exists(music_path):
    try:
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        print("✅ Mixer initialized")

        pygame.mixer.music.load(music_path)
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play(-1)

        print("✅ Music started")

    except Exception as e:
        print("❌ Music error:", e)
else:
    print("❌ File not found:", music_path)

# ---------------------------
# SCREEN
# ---------------------------
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Modi Run – Udta Leader 😂")
clock = pygame.time.Clock()

# ---------------------------
# COLORS
# ---------------------------
BLACK = (0, 0, 0)
SKY = (135, 206, 235)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# ---------------------------
# LOAD IMAGES
# ---------------------------
def load_image(path, size):
    if os.path.exists(path):
        try:
            img = pygame.image.load(path)
            return pygame.transform.scale(img, size)
        except Exception as e:
            print(f"⚠️ Error loading {path}:", e)
    return None

player_img = load_image(player_path, (60, 60))
pillar_img = load_image(pillar_path, (50, 90))

# ---------------------------
# PLAYER
# ---------------------------
player = pygame.Rect(100, 300, 60, 60)
velocity = 0
gravity = 1

# ---------------------------
# DATA STRUCTURES
# ---------------------------
obstacles = []
obstacle_queue = deque()
jump_stack = []

# ---------------------------
# DIALOGUES
# ---------------------------
dialogues = {
    "general": [
        "Mitron… aasman chhoo rahe hain!",
        "Digital hawaon ka safar!",
        "New India… sky edition!"
    ],
    "jump": [
        "Atmanirbhar jump!",
        "Gravity ko challenge!",
        "Yeh jump nahi… vision hai!"
    ],
    "danger": [
        "Obstacle ahead!",
        "Dhyaan se…!",
        "Yeh saazish lagti hai 😆"
    ],
    "gameover": [
        "Game Over 😆",
        "Aap gir gaye!"
    ]
}

dialogue_queue = deque()
current_dialogue = ""
dialogue_timer = 0

def add_dialogue(category):
    if category in dialogues:
        dialogue_queue.append(random.choice(dialogues[category]))

def update_dialogue():
    global current_dialogue, dialogue_timer
    if dialogue_queue and time.time() > dialogue_timer:
        current_dialogue = dialogue_queue.popleft()
        dialogue_timer = time.time() + 2

# ---------------------------
# SCORE
# ---------------------------
font = pygame.font.Font(None, 32)
score = 0

# ---------------------------
# SPAWN OBSTACLE
# ---------------------------
def spawn_obstacle():
    obstacle_queue.append(pygame.Rect(800, 300, 50, 90))

# ---------------------------
# GAME LOOP
# ---------------------------
running = True
while running:
    screen.fill(SKY)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                velocity = -15
                jump_stack.append("jump")
                add_dialogue("jump")

    # Physics
    velocity += gravity
    player.y += velocity

    if player.y > 300:
        player.y = 300

    # Spawn obstacles
    if random.randint(1, 50) == 1:
        spawn_obstacle()

    if obstacle_queue:
        obstacles.append(obstacle_queue.popleft())

    # Move obstacles
    for obs in obstacles:
        obs.x -= 6

        if pillar_img:
            screen.blit(pillar_img, (obs.x, obs.y))
        else:
            pygame.draw.rect(screen, RED, obs)

        if player.colliderect(obs):
            add_dialogue("gameover")
            running = False

    # Remove off-screen obstacles
    obstacles = [obs for obs in obstacles if obs.x > -50]

    # Random dialogues
    if random.randint(1, 120) == 1:
        add_dialogue("general")

    # Draw player
    if player_img:
        screen.blit(player_img, (player.x, player.y))
    else:
        pygame.draw.rect(screen, WHITE, player)

    # Dialogue system
    update_dialogue()
    if current_dialogue:
        text = font.render(current_dialogue, True, BLACK)
        screen.blit(text, (150, 50))

    # Score
    score += 1
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(30)

pygame.quit()
