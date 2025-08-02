# <a target="_blank" href="https://icons8.com/icon/RBgmw-yS6Dig/superhero">Super heroi</a> ícone por <a target="_blank"
# href="https://icons8.com">Icons8</a>
# <a target="_blank" href="https://icons8.com/icon/lXR727d9n3XL/woman-superhero">mulher-super-heroína</a> ícone por <a target="_blank" href="https://icons8.com">Icons8</a>
# <a target="_blank" href="https://icons8.com/icon/n5Rmoi8KYN87/person-supervillain">pessoa-supervilão</a> ícone por <a target="_blank" href="https://icons8.com">Icons8</a>

import pgzero.screen
screen : pgzero.screen.Screen
import pgzrun
from pgzero.rect import Rect
from pgzero.builtins import Actor, keyboard, clock,music
import random
from pygame import Rect
WIDTH = 800
HEIGHT = 400
TITLE = "Vanessa Platformer Test Game"
game_state = "menu"
game_over_counter = 0
hero_visible = True
hero_exiting = False
hero_returning = False
game_state = "menu"
score = 0
music_enabled = True
exit_y = 200
platform_height = 40
exit_width = 100  
exit_rect = Rect((WIDTH - exit_width)//2, exit_y, exit_width, platform_height)
# Botões do menu
buttons = {
    "start": Rect((300, 200), (200, 50)),
    "sound": Rect((300, 270), (200, 50)),
    "exit": Rect((300, 340), (200, 50)),
}
# Herói
class Hero:
    def __init__(self):
        self.images_idle = ["hero_1", "hero_2"]
        self.images_walk = ["hero_walk1", "hero_walk2"]
        self.actor = Actor(self.images_idle[0], (100, HEIGHT - 50))
        self.vx = 0
        self.vy = 0
        self.jumping = False
        self.frame = 0
        self.anim_state = "idle"
    def draw(self):
        self.actor.draw()
    def update(self):
        global score,hero_visible, game_state, game_over_counter,game_state, timer_counter, timer_started
        self.vy += 1
        self.actor.y += self.vy
        self.anim_state = "idle"

        if keyboard.left:
            self.actor.x -= 3
            self.anim_state = "walk"
        elif keyboard.right:
            self.actor.x += 3
            self.anim_state = "walk"
        
        if keyboard.up and not self.jumping:
            self.vy = -15
            self.jumping = True

        for p in platforms:
            if self.actor.colliderect(p) and self.vy > 0:
                self.actor.y = p.top
                self.vy = 0
                self.jumping = False

        if self.actor.y < exit_y and self.actor.colliderect(exit_rect):
            score += 1
            self.actor.y = HEIGHT - 50
         
        for enemy in enemies:
            if hero.actor.colliderect(enemy.actor):
                game_state = "game_over"
    def animate(self):
        self.frame = (self.frame + 1) % len(self.images_idle)
        if self.anim_state == "idle":
            self.actor.image = self.images_idle[self.frame]
        else:
            self.actor.image = self.images_walk[self.frame]
# Inimigos
class Enemy:
    def __init__(self, x, y):
        self.images = ["enemy_walk1", "enemy_walk2"]
        self.actor = Actor(self.images[0], (x, y))
        self.vx = random.choice([-2, 2])
        self.left_limit = x - 50
        self.right_limit = x + 50
        self.frame = 0

    def update(self):
        self.actor.x += self.vx
        if self.actor.x < self.left_limit or self.actor.x > self.right_limit:
            self.vx *= -1
        self.animate()

    def draw(self):
        self.actor.draw()

    def animate(self):
        self.frame = (self.frame + 1) % len(self.images)
        self.actor.image = self.images[self.frame]
# Objetos principais
hero = Hero()
enemies = []
## Constantes
platform_height = 20
exit_width = 100
top_platform_height = 20
top_platform_y = 150
platforms = [
    Rect((0, 380), (600, platform_height)),                # plataforma inferior até x=600
    Rect((600, 330), (200, platform_height)),              # plataforma do meio direita, abaixada 50px (280 + 50 = 330)
    Rect((0, 330), (200, platform_height)),                # plataforma do meio esquerda (exemplo, pode ajustar a largura e posição)
    Rect((0, top_platform_y), ((WIDTH - exit_width) // 2, top_platform_height)),  # topo esquerda
    Rect(((WIDTH + exit_width) // 2, top_platform_y), ((WIDTH - exit_width) // 2, top_platform_height)),  # topo direita
    Rect((150, top_platform_y + 100), (200, platform_height))
]
# Buraco no topo
exit_rect_top = Rect(((WIDTH - exit_width) // 2, top_platform_y), (exit_width, top_platform_height))

def draw():
    global game_state
    screen.clear()
    if game_state == "menu":
        draw_menu()
        
    elif game_state == "play":
        draw_game()

    elif game_state == "game_over":
        screen.draw.text("GAME OVER", center=(WIDTH//2, HEIGHT//2), fontsize=60, color="red")
        draw_game_over()
def draw_game_over():
    global game_state, game_over_counter
    screen.draw.text("GAME OVER", center=(WIDTH//2, HEIGHT//2), fontsize=60, color="red")
    game_over_counter += 1
    if game_over_counter > 60:  # Espera 1 segundo com 60fps
        game_over_counter = 0
        reset_game()
def reset_game():
    global hero, enemies, score, hero_visible, hero_return_timer, game_state

    hero = Hero()
    create_enemies()
    score = 0
    hero_visible = True
    hero_return_timer = 0
    game_state = "play"

    if music_enabled:
        music.play("bgmusic")
def draw_menu():
    screen.draw.text("Platformer Game", center=(400, 100), fontsize=60, color="white")
    for name, rect in buttons.items():
        screen.draw.filled_rect(rect, "gray")
        screen.draw.text(name.capitalize(), center=rect.center, color="white")
def draw_game():
    for p in platforms:
        screen.draw.filled_rect(p, "green")
        screen.draw.text(f"Score: {score}", topleft=(10, 10), fontsize=40, color="white")
    if hero_visible or hero_exiting or hero_returning:
        hero.actor.draw()
    for e in enemies:
        e.draw()
def update():
    if game_state == "play":
        hero.update()
        for e in enemies:
            e.update()
def on_mouse_down(pos):
    global game_state, music_enabled
    if game_state == "menu":
        if buttons["start"].collidepoint(pos):
            game_state = "play"
            draw_game()
            create_enemies()
            if music_enabled:
                music.play("bgmusic")
        elif buttons["sound"].collidepoint(pos):
            music_enabled = not music_enabled
            if music_enabled:
                music.play("bgmusic")
            else:
                music.stop()
        elif buttons["exit"].collidepoint(pos):
            exit()
def create_enemies():
    enemies.clear()
    for i in range(3):
        x_pos = 260 + i * 100  
        e = Enemy(x_pos, 260)  
        enemies.append(e)
def animate_sprites():
    if game_state == "play":
        hero.animate()
        for e in enemies:
            e.animate()
pgzrun.go()


# jogo pensado para crianças de 7 a 10 anos