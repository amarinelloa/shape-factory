from shapes import Box, Cylinder, Sphere
import math


def test_box_triangles():
    box = Box(2, 3, 4)
    assert len(box.triangles()) == 12

def test_box_surface_area():
    box = Box(2, 3, 4)
    assert math.isclose( box.surface_area(), 52)

def test_box_save_writes_name(tmp_path):
    box = Box(2, 3, 4)
    box.save(tmp_path / "test_box.stl")
    with open(tmp_path / "test_box.stl", "r") as f:
        lines = f.readlines()
    assert lines[0].strip() == "solid box"
    assert lines[-1].strip() == "endsolid box"


def test_cylinder_triangles():
    cylinder = Cylinder(2, 5, 8)
    assert len(cylinder.triangles()) == 32

def test_cylinder_surface_area():
    cylinder = Cylinder(2, 5, 100)
    assert math.isclose( cylinder.surface_area(), 28 * math.pi, rel_tol=0.01)

def test_cylinder_save_writes_name(tmp_path):
    cylinder = Cylinder(2, 3, 4)
    cylinder.save(tmp_path / "test_cylinder.stl")
    with open(tmp_path / "test_cylinder.stl", "r") as f:
        lines = f.readlines()
    assert lines[0].strip() == "solid cylinder"
    assert lines[-1].strip() == "endsolid cylinder"

