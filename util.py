import numpy as np

def get_angle(a, b, c):
    # take difference between angle created by ab and x-axis, and bc and x-axis
    # which gives the angle between ab and bc
    radians = np.arctan2(c[1] - b[1], c[0] - b[0]) - np.arctan2(a[1] - b[1], a[0] - b[0])
    angle = np.abs(np.degrees(radians))
    return angle

def get_distance(landmark_list):
    if len(landmark_list) < 2:
        return

    (x1, y1), (x2, y2) = landmark_list[0], landmark_list[1]
    # calculate euclidian distance
    L = np.hypot(x2 - x1, y2 - y1)
    # converting value from 0-1 to 0-1000
    return np.interp(L, [0, 1], [0, 1000])