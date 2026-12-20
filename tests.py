from shapes import Box, Cylinder
import math

box = Box(2, 3, 4)
box.save("box.stl")

assert len(box.triangles()) == 12
assert math.isclose( box.surface_area(), 52)

with open("box.stl", "r") as f:
    lines = f.readlines()
assert lines[0].strip() == "solid box"
assert lines[-1].strip() == "endsolid box"

count = 0
for line in lines:
    if line.strip().startswith("facet"):
        count += 1

assert count == 12

c = Cylinder(radius=2, height=5, segments=8)
assert c.name == "cylinder"

c.triangles()
assert len(c.triangles()) == 16