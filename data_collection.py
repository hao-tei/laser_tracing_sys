import os
import numpy as np
import time
import cv2
import LaserOutput

def save_picture(cap, x, y):
    folder_path = r"./picture"
    ret, frame = cap.read()
    if ret == False:
        return
    file_name = f'{x}_{y}'
    file_path = os.path.join(folder_path, file_name)
    cv2.imwrite(file_path, frame)

if __name__ == '__main__':
    laser = LaserOutput.LaserOutput()
    cap = cv2.VideoCapture(1)
    vx = np.linspace(0, 5, 349)
    vy = np.linspace(0, 5, 237)

    for i, x in enumerate(vx):
        for j, y in enumerate(vy):
            v = [float(x), float(y)]
            laser.output_laser(v)
            save_picture(cap, i, j)
            time.sleep(0.2)
