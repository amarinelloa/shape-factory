from geometry import Vector3

def test_equal_vectors():
    assert (Vector3(1, 2, 3) == Vector3(1, 2, 3))

def test_different_vectors():
    assert (Vector3(1, 2, 3) != Vector3(9, 9, 9))
