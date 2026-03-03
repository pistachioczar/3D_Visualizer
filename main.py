import numpy as np
import cv2 as cv

SCREEN_WIDTH = 768
SCREEN_HEIGHT = 512
FOCAL_LENGTH = 200


# Create a white image
img = np.zeros((SCREEN_HEIGHT, SCREEN_WIDTH, 3), np.uint8)
img[:] = (255, 255, 255)


# Define the 3D coordinates of the points
def translate_coordinates(x, y, z):
    x = FOCAL_LENGTH * (x / z)
    y = FOCAL_LENGTH * (y / z)

    x = SCREEN_WIDTH / 2 + x
    y = SCREEN_HEIGHT / 2 + y

    return x, y


def shift_y(coords, shift):
    coords[1] += shift
    return coords


def shift_x(coords, shift):
    coords[0] += shift
    return coords


def shift_z(coords, shift):
    coords[2] += shift
    return coords


def rotate_x(coords, angle, center):
    angle = np.radians(angle)
    x, y, z = coords
    x -= center[0]
    y -= center[1]
    z -= center[2]

    y_new = (y * np.cos(angle) - z * np.sin(angle)) + center[1]
    z_new = (y * np.sin(angle) + z * np.cos(angle)) + center[2]
    x_new = x + center[0]

    coords = [x_new, y_new, z_new]

    return coords


points = np.array(
    [
        [1, 1, 1],
        [-1, 1, 1],
        [1, -1, 1],
        [-1, -1, 1],
        [1, 1, -1],
        [-1, 1, -1],
        [-1, -1, -1],
        [1, -1, -1],
    ],
    dtype=np.float32,
)

points *= 100

for i in points:

    shift_z(i, 300)

    rotate_x(i, 45, [0, 0, 300])

    x, y = int(translate_coordinates(i[0], i[1], i[2])[0]), int(
        translate_coordinates(i[0], i[1], i[2])[1]
    )
    cv.circle(img, (x, y), 2, (0, 0, 0), -1)


cv.imshow("image", img)
cv.waitKey(0)
cv.destroyAllWindows()
