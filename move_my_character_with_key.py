from pico2d import *

frame = 0
action = {'L_RUN' : (frame * 0, 0, 100, 100),
          'R_RUN' : (frame * 0, 100, 100, 100),
          'L_STAND' :  (frame * 0, 200, 100, 100),
          'R_STAND' : (frame * 0, 300, 100, 100)
          }

running = False
dir = 0

TUK_Width = 1280
TUK_Height = 1024

open_canvas(TUK_Width, TUK_Height)
boy = load_image('animation_sheet.png')
TUK = load_image('TUK_GROUND.png')


def draw_boy(running, dir):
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