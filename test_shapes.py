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

def test_count_facet(tmp_path):
    count = 0
    box = Box(2, 3, 4)
    box.save(tmp_path / "test_box.stl")
    with open(tmp_path / "test_box.stl", "r") as f:
        lines = f.readlines()
    for line in lines:
        if line.strip().startswith("facet"):
            count += 1

    assert count == 12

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

def test_sphere_triangles():
    sphere = Sphere(1, 18, 20)
    assert len(sphere.triangles()) == 680

def test_sphere_surface_area():
    sphere = Sphere(1, 18, 100)
    assert math.isclose(sphere.surface_area(), 4 * math.pi, rel_tol=0.01)

def test_sphere_save_writes_name(tmp_path):
    sphere = Sphere(1, 18, 20)
    sphere.save(tmp_path / "test_sphere.stl")
    with open(tmp_path / "test_sphere.stl", "r") as f:
        lines = f.readlines()
    assert lines[0].strip() == "solid sphere"
    assert lines[-1].strip() == "endsolid sphere"
