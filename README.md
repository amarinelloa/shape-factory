# Shape Factory

## What is this?

Shape Factory is a small Python project created as a learning experience.

The main goal is to practise Python programming, especially working with classes and understanding how objects can be used to represent real-world things. The project focuses on creating basic 3D shapes and exploring their properties.

With this project, you can:

* Create a box.
* Create a cylinder.
* Create a sphere.
* Calculate the surface area of each shape.
* Generate 3D models and save them as STL files.

## How do I use it?

First, download or clone this repository and open its folder. You only need Python installed.

You can create shapes by importing them into your Python code. For example:

```python
from shapes import Box, Cylinder, Sphere

box = Box(2, 3, 4)
print(box.surface_area())
box.save("box.stl")

cylinder = Cylinder(2, 3, 20)
print(cylinder.surface_area())
cylinder.save("cylinder.stl")

sphere = Sphere(2, 15, 20)
print(sphere.surface_area())
sphere.save("sphere.stl")
```

The last number of the Cylinder is the number of segments. If it is bigger, the circle looks rounder.

You can then calculate their surface areas or save them as STL files.

## How do I run the tests?

The project includes tests to check that the shapes and geometry calculations are working correctly.

First, make sure `pytest` is installed by running:

```bash
pip install pytest
```

Then, to run all tests, open a terminal in the project folder and type:

```bash
pytest
```

This will run the tests for both the geometry and the different shapes.

## What doesn't it do yet?

This project is still a learning experience, so there are some limitations:

* It doesn't display 3D models visually.
* It doesn't provide a graphical interface.
* It doesn't include advanced 3D modelling or editing features.
* There is still room to improve the code, add new shapes, and expand the tests.

## Learning goals

Besides building something that works, this project is an opportunity to practise:

* Understanding Python classes and objects.
* Learning about inheritance and how different classes can work together.
* Creating basic 3D shapes, such as a box, cylinder, and sphere.
* Working with geometry and basic mathematical calculations.
* Using Git and GitHub for version control.
* Learning common Git commands and workflows.
* Writing and running tests with `pytest`.
* Using GitHub Actions and `.yml` files to automate tests and validate changes.
