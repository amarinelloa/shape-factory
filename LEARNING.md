# Learning notes – Shape Factory (Week 2)

## Day 1 – 18 Dec 2026
- **Learned:** inheritance (a child class gets the parent's methods), override (the child replaces a method), the "is a" test (a Box is a Shape, not a Vector3), `NotImplementedError`, and `self` is always the real object (the box).
- **Built:** new repo `shape-factory`; `geometry.py` (Vector3, Triangle); `Shape` parent with `surface_area()`; `Box(Shape)` with 12 triangles; `tests.py` (12 triangles, area 52).
- **Stopped at:** PR #2 merged, clean main.
- **Hard:** why a parent with no attributes is useful (clear after building Box first). `git add` is a photo: add again after changes. AI text sounds right but can be wrong: check it against the diff.
- **Next:** Day 2 – save the Box as an STL file and open it in Blender.