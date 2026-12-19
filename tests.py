from shapes import Box
import math

box = Box(2, 3, 4)
box.save("box.stl")

assert len(box.triangles()) == 12
assert math.isclose( box.surface_area(), 52)

with open("box.stl", "r") as f:
    lines = f.readlines()
assert lines[0].strip() == "solid shape"
assert lines[-1].strip() == "endsolid shape"

count = 0
for line in lines:
    if line.strip().startswith("facet"):
        count += 1

assert count == 12
