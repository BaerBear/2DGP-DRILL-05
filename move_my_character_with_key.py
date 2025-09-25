from pico2d import *

TUK_Width = 1280
TUK_Height = 1024

open_canvas(TUK_Width, TUK_Height)
boy = load_image('animation_sheet.png')
TUK = load_image('TUK_GROUND.png')

frame = 0

while True:
    clear_canvas()
    TUK.draw(TUK_Width // 2, TUK_Height // 2)
    boy.clip_draw(frame * 100, 0, 100, 100, 100, 100)
    update_canvas()
    frame = (frame + 1) % 8
    delay(0.1)

close_canvas()