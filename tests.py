from shapes import Box, Cylinder, Sphere
from geometry import Vector3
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
assert len(c.triangles()) == 32

assert (Vector3(1, 2, 3) == Vector3(9, 9, 9)) == False
assert (Vector3(1, 2, 3) == Vector3(1, 2, 3)) == True

s = Sphere(radius=1, rings=18, segments=20)
assert s.name == "sphere"
assert len(s.triangles()) == 680

