# OS ENVIRON
import os

os.environ["SDL_VIDEODRIVER"] = "wayland"
os.environ["SDL_VIDEO_WAYLAND_WMCLASS"] = "floppy-bird"
os.environ["SDL_VIDEO_X11_WMCLASS"] = "floppy-bird"

# LIBS
import pygame
import time
import random

# WINDOW
WIDTH = 1280
HEIGHT = 720

# INIT
pygame.init()
pygame.display.set_caption("Flappy Bird")
icon = pygame.image.load("/usr/share/icons/hicolor/48x48/apps/floppy-bird.png")
pygame.display.set_icon(icon)
display = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.flip()
pygame.event.pump()
run = True
GameOver = False
GameStart = True
restart_button = pygame.transform.scale(pygame.image.load("textures/buttons/restart.png").convert_alpha(), (90, 90))
play_button = pygame.transform.scale(pygame.image.load("textures/buttons/start.png").convert_alpha(), (90, 90))
set_button_hov = pygame.transform.scale(pygame.image.load("textures/buttons/settings_hover.png").convert_alpha(), (60, 60))
set_button = pygame.transform.scale(pygame.image.load("textures/buttons/settings.png").convert_alpha(), (60, 60))
restart_button_hov = pygame.transform.scale(pygame.image.load("textures/buttons/restart_hover.png").convert_alpha(), (90, 90))
play_button_hov = pygame.transform.scale(pygame.image.load("textures/buttons/start_hover.png").convert_alpha(), (90, 90))
gameover_title = pygame.transform.scale(pygame.image.load("textures/titles/gameover.png").convert_alpha(), (500, 100))
flappybird_title = pygame.transform.scale(pygame.image.load("textures/titles/mainmenu.png").convert_alpha(), (600, 150))


# SETTINGS

## FPS
fps = 2000

## Colors
theme = 0
themes = ["classic", "special", "cloudy"]
bg = pygame.transform.scale(pygame.image.load("textures/background/background_" + themes[theme] + ".png").convert(), (WIDTH, HEIGHT))

## Physics
min_lift_velocity = 100
clock_place = 850
pipe_speed = 30
velocity = 25
gravity = 5
lift = 30
dt = 50

## Sizes
score_x_size = 50
score_distance = -2
bird_x_size = 50
bird_y_size = 40
min_pipe = 150
max_pipe = 100
pipe_width = 90
pipe_distance = 100

# NUM KEYS
num_keys = []
for i in range(10):
    num_keys.append((getattr(pygame, f"K_{i}"), getattr(pygame, f"K_KP{i}"), getattr(pygame, f"K_KP_{i}")))

# CLOCK
clock = 0

# BIRD
bird_animation = 1
birdtex =  pygame.image.load("textures/bird/bird_00" + str(bird_animation) + ".png")
bird = pygame.transform.scale(pygame.image.load("textures/bird/bird_001.png").convert_alpha(), (bird_x_size,bird_y_size))
birdy = display.get_height()/2-bird_y_size

# PIPES
pipes = []
pipeup = pygame.transform.scale_by(t := pygame.image.load("textures/pipes/" + themes[theme] + "_pipe_up.png").convert_alpha(), pipe_width / t.get_width())
pipedown = pygame.transform.scale_by(t := pygame.image.load("textures/pipes/" + themes[theme] + "_pipe_down.png").convert_alpha(), pipe_width / t.get_width())

# SCORE BOARD
score = 0
score_y_size = score_x_size/2*3+score_x_size/10
score_textures = []

for i in range(10):
    score_textures.append(pygame.transform.scale(pygame.image.load("textures/score/score_0" + str(i) + ".png").convert_alpha(),(score_x_size, score_y_size),))

def restart():
    global GameOver, clock, birdy,score, pipe_speed, pipes, velocity, bird_animation, click
    display.fill((255, 255, 255))
    birdy = display.get_height()/2-bird_y_size
    clock = 0
    GameOver = False
    score = 0
    pipe_speed = 30
    pipes = []
    velocity = 25
    bird_animation = 1

def start():
    global GameStart
    GameStart = False

# Copyrights
small_font = pygame.font.SysFont(["dejavusans", "liberationsans", "notosans"], 14)
copyright_color = (255, 255, 255)
copyright_surf = small_font.render("Copyright © 2026 Mustafa-code-95", True, copyright_color)
copyright_rect = copyright_surf.get_rect(topright=(WIDTH - 10, 2))


# BUTTONS
class Button():
    def __init__(self, pos:int, img, img_hov, scale:int, command=restart):
        self.button = img
        self.button_hov = img_hov
        self.scale_x = scale[0]
        self.scale_y = scale[1]
        self.pos_x = pos[0]
        self.pos_y = pos[1]
        self.command = command

    def on_mouse_hover(self):
        mouse = pygame.mouse.get_pos()
        return mouse[0] > self.pos_x and mouse[0] < self.pos_x + self.scale_x and mouse[1] > self.pos_y and mouse[1] < self.pos_y + self.scale_y
    
    def update(self):
        if self.on_mouse_hover():
            if click:
                self.command()
            else:
                display.blit(self.button_hov, (self.pos_x, self.pos_y))
        else:
            display.blit(self.button, (self.pos_x, self.pos_y))


restart_btn = Button([display.get_width()/2-45, 500], restart_button, restart_button_hov, [90, 90], command=restart)
restart_tex = pygame.image.load("textures/buttons/restart.png").convert()


# SPACE
space = False

def player_hit(pipe):
    return (birdy < pipe[1]-pipe_distance or birdy+bird_y_size > pipe[1]+pipe_distance) and display.get_width()/2+bird_x_size/2 > pipe[0] and display.get_width()/2-bird_x_size/2 < pipe[0]+pipe_width


def add_pipe():
    pipes.append([display.get_width(),random.randint(min_pipe+pipe_distance, display.get_height()-(max_pipe+pipe_distance))])


def show_scoreboard():
    global score, score_textures
    for i in range(len(str(score))):
        display.blit(score_textures[int(str(score)[i])], ((display.get_width()/2-(len(str(score))*(score_x_size+score_distance)-score_distance)/2)+i*(score_x_size+score_distance), 20))

def show_pipes():
    global pipes
    for pipe in pipes:
        display.blit(pipeup, pipeup.get_rect(bottomleft=(pipe[0], pipe[1]-pipe_distance)))
        display.blit(pipedown, pipedown.get_rect(topleft=(pipe[0], pipe[1]+pipe_distance)))


def update():
    global pipes, GameOver, GameStart, bird_animation, birdtex, pipe_speed, run, score_board, score_font, score, pipe_color, hue
    display.blit(bg, (0, 0))
    if not GameStart and clock % 25 == 0 and velocity > -25:
        bird_animation += 1
        if bird_animation in (3,4):
            bird_animation = 1
        birdtex =  pygame.image.load("textures/bird/bird_00" + str(bird_animation) + ".png")
    elif not GameStart and velocity <= -25:
        bird_animation = 3
        birdtex =  pygame.image.load("textures/bird/bird_00" + str(bird_animation) + ".png")
    if not GameStart and (clock % clock_place) == 0:
        add_pipe()
        score += 1
        if score % 1 == 0:
            pipe_speed += 1
        show_scoreboard()
    if not GameStart:
        for pipe in pipes:
            if player_hit(pipe):
                GameOver = True
            if pipe[0] > -pipe_width:
                pipe[0] -= pipe_speed/dt
    pipes = [pipe for pipe in pipes if pipe[0] >= -pipe_width]
    show_pipes()
    bird = pygame.transform.scale(birdtex, (bird_x_size, bird_y_size))
    display.blit(bird, (display.get_width()/2 - bird_x_size/2, birdy))
    if not GameStart:
        show_scoreboard()
    if GameOver:
        display.blit(gameover_title, (display.get_width()/2-250, 150))
    display.blit(copyright_surf, copyright_rect)


while run:
    startbtn = Button([display.get_width()/2-45, 500], play_button, play_button_hov, [90, 90], command=start)
    settings = Button([15, 15], set_button, set_button_hov, [60, 60], command=lambda:None)
    while GameStart and run:
        click = False
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                    start()
            if event.type == pygame.QUIT:
                GameStart = False
                run = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                click = True
        if GameStart:
            update()
        startbtn.update()
        settings.update()
        display.blit(flappybird_title, (display.get_width()/2-300, 100))
        pygame.display.update()
        time.sleep(10/fps)
    if run:
        while not GameOver and run:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    GameOver = True
                    run = False
                if space and event.type == pygame.MOUSEBUTTONUP:
                    space = False
                if not space and event.type == pygame.MOUSEBUTTONDOWN:
                    velocity = lift
                    space = True
                if event.type == pygame.KEYDOWN:
                    if not space and event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER) and velocity < min_lift_velocity:
                        velocity = lift
                        space = True
                if event.type == pygame.KEYUP:
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                        space = False
            velocity -= gravity/dt
            if birdy+bird_y_size > display.get_height()-1 and velocity < 0 or birdy < 1 and velocity > 0:
                velocity = 0
            birdy -= velocity/dt
            update()
            pygame.display.update()
            time.sleep(1/fps)
            clock += 1
        print(score)
    if run:
        while GameOver and run:
            click = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    GameOver = False
                    run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    click = True
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                        restart()
            display.blit(bg, (0, 0))
            show_pipes()
            display.blit(bird, (display.get_width()/2 - bird_x_size/2, birdy))
            display.blit(gameover_title, (display.get_width()/2-250, 150))
            show_scoreboard()
            restart_btn.update()
            display.blit(copyright_surf, copyright_rect)
            pygame.display.update()
            time.sleep(0.05)



pygame.quit()

