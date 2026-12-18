from shapes import Box
import math

box = Box(2, 3, 4)
assert len(box.triangles()) == 12
assert math.isclose( box.surface_area(), 52)