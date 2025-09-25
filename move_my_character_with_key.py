from pico2d import *

frame = 0
action = {'L_RUN' : (100, 0, 100, 100),
          'R_RUN' : (100, 100, 100, 100),
          'L_STAND' :  (100, 200, 100, 100),
          'R_STAND' : (100, 300, 100, 100)
          }

running = False
dir = 1
bx = 100
by = 100

TUK_Width = 1280
TUK_Height = 1024

open_canvas(TUK_Width, TUK_Height)
boy = load_image('animation_sheet.png')
TUK = load_image('TUK_GROUND.png')


def draw_boy(running, dir):
    global frame
    global bx, by
    if running:
        if dir == 1:
            state = 'R_RUN'
        else:
            state = 'L_RUN'
    else:
        if dir == 1:
            state = 'R_STAND'
        else:
            state = 'L_STAND'
    sx, sy, sw, sh = action[state]
    boy.clip_draw(frame * sx, sy, sw, sh, bx, by, 150, 150)
    pass

def handle_events():
    global running
    global dir
    pass

while True:
    clear_canvas()
    TUK.draw(TUK_Width // 2, TUK_Height // 2)
    draw_boy(running, dir)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    delay(0.1)

close_canvas()