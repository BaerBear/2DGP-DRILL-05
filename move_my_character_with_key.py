from pico2d import *

frame = 0
action = {'L_RUN' : (100, 0, 100, 100),
          'R_RUN' : (100, 100, 100, 100),
          'L_STAND' :  (100, 200, 100, 100),
          'R_STAND' : (100, 300, 100, 100)
          }

running = False
state = 'R_STAND'
dirX = 0
dirY = 0
bx = 100
by = 100
speed = 30

TUK_Width = 1280
TUK_Height = 1024

open_canvas(TUK_Width, TUK_Height)
boy = load_image('animation_sheet.png')
TUK = load_image('TUK_GROUND.png')


def draw_boy():
    global bx, by, frame
    if running:
        bx += dirX * speed
        by += dirY * speed
        bx = max(30, min(bx, TUK_Width - 30))
        by = max(70, min(by, TUK_Height - 70))
    sx, sy, sw, sh = action[state]
    boy.clip_draw(frame * sx, sy, sw, sh, bx, by, 150, 150)

def handle_events():
    global running, state, dirX, dirY
    for event in get_events():
        if (event.type == SDL_QUIT
                or (event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE)):
            close_canvas()
            exit()
        elif event.type == SDL_KEYDOWN:
            running = True
            if event.key == SDLK_LEFT:
                dirX, state = -1, 'L_RUN'
            elif event.key == SDLK_RIGHT:
                dirX, state = 1, 'R_RUN'
            elif event.key == SDLK_UP:
                dirY = 1
                state = 'L_RUN' if 'L_' in state else 'R_RUN'
            elif event.key == SDLK_DOWN:
                dirY = -1
                state = 'L_RUN' if 'L_' in state else 'R_RUN'
        elif event.type == SDL_KEYUP:
            if event.key in [SDLK_LEFT, SDLK_RIGHT]:
                dirX, running = 0, dirY != 0
                if not running:
                    state = 'L_STAND' if event.key == SDLK_LEFT else 'R_STAND'
            elif event.key in [SDLK_UP, SDLK_DOWN]:
                dirY, running = 0, dirX != 0
                if not running:
                    state = 'L_STAND' if 'L_' in state else 'R_STAND'

while True:
    clear_canvas()
    TUK.draw(TUK_Width // 2, TUK_Height // 2)
    draw_boy()
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    delay(0.1)

close_canvas()