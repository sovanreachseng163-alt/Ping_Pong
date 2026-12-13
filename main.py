# Imports
from pygame import *
from random import randint

# Window & background setup
window = display.set_mode((600, 500))
display.set_caption("Ping Pong Game")
background = (200, 255, 255)

dt = 0

# Classes
class GameSprite(sprite.Sprite):
    def __init__(self, sprite_image, sprite_x, sprite_y, sprite_speed):
        super().__init__()
        self.image = image.load(sprite_image)
        self.speed_x = sprite_speed
        self.speed_y = sprite_speed
        self.rect = self.image.get_rect()
        self.rect.x = sprite_x
        self.rect.y = sprite_y
    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:   # must not exceed top boundary
            self.rect.y -= self.speed_y * dt
        if keys[K_s] and self.rect.y < 365: # must not exceed bottom boundary
            self.rect.y += self.speed_y * dt
        self.draw()

    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed_y * dt
        if keys[K_DOWN] and self.rect.y < 365:
            self.rect.y += self.speed_y * dt
        self.draw()

# Sprites & labels
player1 = Player('racket.png', 50, 175, 300)
player2 = Player('racket.png', 500, 175, 300)

ball = GameSprite('tennis-ball.png', 200, 200, 200)
ball.direction_x = randint(0, 1)
ball.direction_y = randint(0, 1)

if ball.direction_x == 0:
    ball.speed_x *= -1
if ball.direction_y == 0:
    ball.speed_y *= -1

font.init()
font_base = font.Font(None, 50)

p1_lose_label = font_base.render('Player 1 LOST!', True, (180, 0, 0))
p2_lose_label = font_base.render('Player 2 LOST!', True, (180, 0, 0))

# Game state & game loop
clock = time.Clock()

p1_lost = False

game_running = True
game_finished = False
while game_running:
    dt = clock.tick(60) / 1000  # Calculate the time passed since the last frame

    for e in event.get():
        if e.type == QUIT:  # Handle the quit event
            game_running = False

    if game_finished == False:
        window.fill(background)   # Refresh the frame with the background image

        player1.update_l()
        player2.update_r()

        # Ball update
        ball.rect.x += ball.speed_x * dt
        ball.rect.y += ball.speed_y * dt

        # Deflects the ball if it hits the rackets
        if (sprite.collide_rect(ball, player1) or sprite.collide_rect(ball, player2)):
            ball.speed_x *= -1

        # Deflects the ball if it hits the top and bottom edge
        if (ball.rect.y <= 0 or ball.rect.y >= 452):
            ball.speed_y *= -1

        # Player 1 loses if the ball touches the left edge
        if (ball.rect.x <= 0):
            game_finished = True
            p1_lost = True

        # Player 2 loses if the ball touches the right edge
        if (ball.rect.x >= 552):
            game_finished = True

        ball.draw()
    else:
        if p1_lost:
            window.blit(p1_lose_label, (175, 220))
        else:
            window.blit(p2_lose_label, (175, 220))

    display.update()
    