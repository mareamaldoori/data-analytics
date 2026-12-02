# Maream Aldoori
# Data Analytics

import math
length = float(input("Enter the length of the room: "))
width = float(input("Enter the width of the room: "))

tiles_per_box = 12

area = length * width
boxes = math.ceil(area / tiles_per_box)

extra_tiles = area * 1.10
total_boxes = math.ceil(extra_tiles / tiles_per_box)

print(f"Boxes needed: {boxes}")
print(f"Total boxes with extra tiles: {total_boxes}")