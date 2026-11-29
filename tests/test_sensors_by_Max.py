from test_sensors_by_Max import read_walls
from time import sleep

while True:
    walls = read_walls()

    print(walls)

    sleep(0.2)
