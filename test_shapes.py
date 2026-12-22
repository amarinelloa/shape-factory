from shapes import Box, Cylinder, Sphere
import math

def test_box_triangles():
    box = Box(2, 3, 4)
    assert len(box.triangles()) == 12

def test_box_surface_area():
    box = Box(2, 3, 4)
    assert math.isclose( box.surface_area(), 52)
