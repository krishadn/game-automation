import keyboard
import mss
import cv2
import numpy
from time import time, sleep
import pyautogui

pyautogui.PAUSE = 0

print("Press 's' to start playing.")
print("Once started press 'q' to quit.")
keyboard.wait('s')
left = True
x = 400
y = 880
sct = mss.mss()

dimensions = {
    'left': 350,
    'top': 800,
    'width': 120,
    'height': 120
}

anthill = cv2.imread("anthill.png")
tree = cv2.imread("tree.png")
cloud = cv2.imread("cloud.png")


obstacles = [anthill, cloud, tree]

arrow_keys = {
    "cloud": "up",
    "tree": "right",
    "anthill": "down"
}
obstacle = None

fps_time = time()
num = 0
while True:
    ## TODO 1: Detect Obstacle
    # for d in dimensions:
    scr = numpy.array(sct.grab(dimensions))

    for idx,obs in enumerate(obstacles):
        # num +=1
        w = obs.shape[1]
        h = obs.shape[0]
        scr_remove = scr[:, :, :3]
        result = cv2.matchTemplate(scr_remove, obs, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(result)
        print(f"Max Val: {max_val} Max Loc: {max_loc}")
        src = scr.copy()
        # cv2.imwrite(f'Screen_Shot{num}.jpg', scr)  DO NOT MIND
        if max_val > .85:
            if idx == 0:
                obstacle = "anthill"
            if idx == 1:
                obstacle = "cloud"
            if idx == 2:
                obstacle = "tree"

    ## TODO 2: Determine which obstacle
    ## TODO 3: Act Accordingly
    print(obstacle)
    print(arrow_keys[obstacle])
    pyautogui.press(arrow_keys[obstacle], presses=2)
    sleep(0.05)

    if keyboard.is_pressed('q'):
        break

    print('FPS: {}'.format(1 / (time() - fps_time)))
    fps_time = time()