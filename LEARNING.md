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

## Day 3 – 20 Dec 2026
- **Learned:** `super().__init__(...)`: the child gives values to the parent; one object, one `self`. Values fill the seats by order, or by name (`name="box"`). ABC + `@abstractmethod`: a child that forgets `triangles()` crashes when it is made, not later. ABC checks the method exists; tests check it is right. Circle corners: `x = r*cos(angle)`, `y = r*sin(angle)`, radians, `step = 2*pi/segments`, `angle = step*i`, and `%` to close the circle: `nxt = (i + 1) % segments`.
- **Built:** every shape has a name in `solid`/`endsolid`. `Shape` is an ABC. `Cylinder(radius, height, segments)` with side walls and two lids (pizza slices around a center point), all normals out in Blender. Tests check the names and 32 triangles for 8 segments.
- **Stopped at:** PR #6 merged, clean main.
- **Hard:** `angle = step * i` (I divided by `i` twice first), the next-corner wrap-around, and lid order (top and bottom need opposite orders). Captions and PR text with no false lines. Answering every part of a question before I send.
- **Next:** Day 4: `@dataclass` (free `__eq__` for Vector3) and a new child: Sphere.

## Day 4 – 21 Dec 2026
* Learned: `==` on my own objects only checks "same object" unless I write `__eq__`. `@dataclass` writes `__init__`, `__repr__` and `__eq__` from the field list (`x: float` lines at the top of the class, not inside `__init__`). With no fields, everything is "equal". The free `__eq__` uses `==` on floats, so computed points need `math.isclose`. ABC only checks that the method name exists, when the object is made.
* Built: `Vector3` is a dataclass. `Sphere(radius, rings, segments)`: stack of rings (`z = r*cos`, `ring_r = r*sin`, `step_down = pi/rings`), a list of lists of points, walls between neighbour rings with `%`, caps at both poles, `sphere_points[-1]` for the last ring. All faces grey in Blender. Tests: equal + different vectors, 680 triangles.
* Stopped at: PR #8 merged, clean main.
* Hard: cos vs sin for height and slice size; the stick is Z, slices lie flat; fence posts (stops vs gaps, range from 0 on a list); [ring][point] order; return inside a loop; slowing down on commits (amend, diff before commit).
* Next: Day 5: pytest, real tests with names.

## Day 5 – 22 Dec 2026
- **Learned:** pytest runs functions that start with `test_`, continues after a failure and shows the real values. A test needs `assert`, not `return`. Counting uses `==`, measuring uses `math.isclose` with `rel_tol`. The expected number comes from my own math, not from the output. `tmp_path` is an empty folder that pytest gives to a test.
- **Built:** `test_shapes.py` (10 tests for Box, Cylinder, Sphere) and `test_geometry.py` (2 tests for Vector3). Removed the old `tests.py`.
- **Stopped at:** PR #10 merged, clean main, 12 tests pass.
- **Hard:** a test without `assert` passes but checks nothing. `tmp_path` inside quotes is only text. Short captions with the right file names.
- **Next:** Day 6: GitHub Actions, the tests run on every push.

## Day 6 – 23 Dec 2026
- **Learned:** GitHub Actions runs my recipe (a workflow in `.github/workflows/`) on a new, empty computer on every push. `uses` takes a ready-made step, `run` types a command, `with` gives settings. Exit code 0 is green, any other number is red. A merge is also a push to `main`.
- **Built:** `tests.yml`: gets the code, installs Python 3.15 and pytest, runs the 12 tests. A ruleset on GitHub blocks a merge into `main` if `validate` is not green.
- **Stopped at:** PR #12 merged, clean main, 12 tests pass on GitHub.
- **Hard:** YAML was new: the spaces, and which step the settings belong to. Exact file names in captions (`tests.yml`, not `test.yml`).
- **Next:** Day 7: README and Release v1.0.

## Day 7 – 23 Dec 2026
- **Learned:** a README answers: what is it, how to use it, how to test it, what is missing. Few segments make a square, not a circle: more segments bring the area closer to the math. A tag is a sticker on one commit. A silent wrong number is worse than a crash.
- **Built:** README.md, tag v1.0 and the GitHub Release v1.0. Issue #15: shapes must refuse impossible values.
- **Stopped at:** PR #14 merged, Week 2 finished.
- **Hard:** AI text sounded right but forgot that the tests need pytest. I am the checker.
- **Next:** Week 3: Photo Organizer. Later: fix issue #15 with `raise ValueError`.
