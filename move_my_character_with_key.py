from pico2d import *

frame = 0
action = {'L_RUN' : (100, 0, 100, 100),
          'R_RUN' : (100, 100, 100, 100),
          'L_STAND' :  (100, 200, 100, 100),
          'R_STAND' : (100, 300, 100, 100)
          }

running = False
state = 'R_STAND'
dirX = 1
dirY = 1
bx = 100
by = 100
speed = 5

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
        bx = max(30, min(bx, TUK_Width))
        by = max(90, min(by, TUK_Height))
    sx, sy, sw, sh = action[state]
    boy.clip_draw(frame * sx, sy, sw, sh, bx, by, 150, 150)

def handle_events():
    global running, state, dirX, dirY

    for event in get_events():
        if (event.type == SDL_QUIT
                or (event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE)):
            close_canvas()
            exit()


while True:
    clear_canvas()
    TUK.draw(TUK_Width // 2, TUK_Height // 2)
    draw_boy()
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    delay(0.1)

close_canvas()