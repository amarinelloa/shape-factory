# Learning notes – Shape Factory (Week 2)

## Day 1 – 18 Dec 2026
- **Learned:** inheritance (a child class gets the parent's methods), override (the child replaces a method), the "is a" test (a Box is a Shape, not a Vector3), `NotImplementedError`, and `self` is always the real object (the box).
- **Built:** new repo `shape-factory`; `geometry.py` (Vector3, Triangle); `Shape` parent with `surface_area()`; `Box(Shape)` with 12 triangles; `tests.py` (12 triangles, area 52).
- **Stopped at:** PR #2 merged, clean main.
- **Hard:** why a parent with no attributes is useful (clear after building Box first). `git add` is a photo: add again after changes. AI text sounds right but can be wrong: check it against the diff.
- **Next:** Day 2 – save the Box as an STL file and open it in Blender.

## Day 2 – 19 Dec 2026
- **Learned:** ASCII STL format (a vertex is one corner; a facet block is one triangle; solid/endsolid wrap the file), writing files with `open(path, "w")` and `\n`, f-strings with many `{ }`, dots go big to small (`triangle.a.x`), `__repr__` is for humans and not for files. Corner order decides the normal: swap 2 corners and the normal flips (right-hand rule).
- **Built:** `Shape.save(path)` writes any shape as an ASCII STL. Fixed the Box corner order so all normals point out (all blue in Blender). Tests check the first line, the last line and 12 facets. `box.stl` is in `.gitignore`.
- **Stopped at:** PR #4 merged, clean main.
- **Hard:** finding which triangle was wrong on each face (no "always the second" rule: ask "where is outside?"). Writing a commit caption that matches the diff, with no false lines.
- **Next:** Day 3: `super()`, abstract base class, and a Cylinder.