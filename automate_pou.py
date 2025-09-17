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

sct = mss.mss()

# change value if with or without ad
ad = True

if (ad):
    dimensions = {
        'left': 930,
        'top': 550,
        'width': 220,
        'height': 250
    }

    anthill = cv2.imread("anthill_ad.png")
    tree = cv2.imread("tree_ad.png")
    cloud = cv2.imread("cloud_ad.png")
else:
    dimensions = {
            'left': 740,
            'top': 600,
            'width': 220,
            'height': 250
        }
    anthill = cv2.imread("anthill.png")
    tree = cv2.imread("tree.png")
    cloud = cv2.imread("cloud.png")


while True:
    scr = numpy.array(sct.grab(dimensions))
    
    # Cut off alpha
    scr_remove = scr[:,:,:3]    
    src = scr.copy()

    results = [cloud, tree, anthill]
    # obs = ['cloud', 'tree', 'anthill']
    arrow_keys = ['up', 'right', 'down']
    match_val = float('-inf')
    match_loc = None
    item_index = None

    for ind, item in enumerate(results):
        res = cv2.matchTemplate(scr_remove, item, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(res)

        if max_val > match_val:
            match_val = max_val
            match_loc = max_loc
            item_index = ind

    key = 'a'

    if match_val > 0.8:
        # print(obs[item_index])
        key = arrow_keys[item_index]


    cv2.imshow('Screen Shot', scr)
    cv2.waitKey(1)
    if key != 'a':
        pyautogui.press(key)
    sleep(.15)
    if keyboard.is_pressed('q'):
        break

