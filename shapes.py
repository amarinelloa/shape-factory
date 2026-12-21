from geometry import Vector3, Triangle
from abc import ABC, abstractmethod
import math


class Shape(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def triangles(self):
        pass

    def surface_area(self):
        all_triangles = self.triangles()
        area = 0
        for t in all_triangles:
            area += t.area()

        return area

    def save(self, path):
        all_triangles = self.triangles()
        with open(path, "w") as f:
            f.write(f"solid {self.name}\n")
            for triangle in all_triangles:
                triangle_normal = triangle.normal()
                f.write(f"facet normal {triangle_normal.x} {triangle_normal.y} {triangle_normal.z}\n")
                f.write(" outer loop\n")
                f.write(f"  vertex {triangle.a.x} {triangle.a.y} {triangle.a.z}\n")
                f.write(f"  vertex {triangle.b.x} {triangle.b.y} {triangle.b.z}\n")
                f.write(f"  vertex {triangle.c.x} {triangle.c.y} {triangle.c.z}\n")
                f.write(" endloop\n")
                f.write("endfacet\n")
            f.write(f"endsolid {self.name}\n")
 


class Box(Shape):
    def __init__(self, width, depth, height):
        super().__init__(name="box")
        self.width = width
        self.depth = depth
        self.height = height

    def triangles(self):   

        p1 = Vector3(0, 0, 0)
        p2 = Vector3(self.width, 0, 0)
        p3 = Vector3(0, self.depth, 0)
        p4 = Vector3(self.width, self.depth, 0)
        p5 = Vector3(0, 0, self.height)
        p6 = Vector3(self.width, 0, self.height)
        p7 = Vector3(0, self.depth, self.height)
        p8 = Vector3(self.width, self.depth, self.height)

        low_square = [Triangle(p1 , p3, p2), Triangle(p2, p3, p4)]
        top_square = [Triangle(p5 , p6, p7), Triangle(p6, p8, p7)]
        left_square = [Triangle(p3, p1, p5), Triangle(p3, p5, p7)]
        right_square = [Triangle(p2, p4, p6), Triangle(p6, p4, p8)]
        back_square = [Triangle(p4, p3, p7), Triangle(p4, p7, p8)]
        front_square = [Triangle(p1, p2, p5), Triangle(p5, p2, p6)]

        all_triangles = (
            low_square + top_square +
            front_square + back_square +
            left_square + right_square
        )

        return all_triangles

class Cylinder(Shape):
    def __init__(self, radius, height, segments):
        super().__init__(name="cylinder")
        self.radius = radius
        self.height = height
        self.segments = segments

    def triangles(self):
        bottom = []
        top = []
        full_circle = 2 * math.pi
        step = full_circle / self.segments

        for i in range(self.segments):
            angle = step * i     
            x = self.radius * math.cos(angle)  # how far right
            y = self.radius * math.sin(angle)  # how far up
            bottom.append(Vector3(x, y, 0))
            top.append(Vector3(x, y, self.height))
        all_triangles = []
        center_bottom = Vector3(0, 0, 0)
        center_top = Vector3(0, 0, self.height)

        for i in range(self.segments):
            nxt = (i + 1) % self.segments
            all_triangles.append(Triangle(bottom[i], bottom[nxt], top[i]))
            all_triangles.append(Triangle(top[nxt], top[i], bottom[nxt]))
            all_triangles.append(Triangle(bottom[i], center_bottom, bottom[nxt]))
            all_triangles.append(Triangle(center_top, top[i], top[nxt]))

        return all_triangles

class Sphere(Shape):
    def __init__(self, radius, rings, segments):
        super().__init__(name="sphere")
        self.radius = radius
        self.rings = rings
        self.segments = segments


    def _ring_points(self):
        step_down =  math.pi/self.rings
        step_around = 2*math.pi / self.segments
        sphere_points = []

        for j in range(1, self.rings):
            z = math.cos(step_down * j)  * self.radius
            ring_r = math.sin(step_down * j ) * self.radius
            circle = []

            for i in range(self.segments):
                angle = step_around * i
                x = ring_r * math.cos(angle)
                y = ring_r* math.sin(angle)
                circle.append(Vector3(x, y, z))
            sphere_points.append(circle)
        return sphere_points

    def triangles(self):
        sphere_points = self._ring_points()
        all_triangles = []
        top_point = Vector3(0, 0, self.radius)
        bottom_point = Vector3(0, 0, -self.radius)

        for j in range(len(sphere_points) - 1):
            nxt_ring = (j + 1)
            upper = sphere_points[j] 
            lower = sphere_points[nxt_ring] 

            for i in range(self.segments):
                nxt_segments = (i + 1) % self.segments
                all_triangles.append(Triangle(upper[nxt_segments],upper[i], lower[i]))
                all_triangles.append(Triangle(lower[i], lower[nxt_segments], upper[nxt_segments]))

        upper = sphere_points[0]
        lower = sphere_points[-1]
        for i in range(self.segments):
            nxt_segments = (i + 1) % self.segments
            all_triangles.append(Triangle(upper[i], upper[nxt_segments], top_point))
            all_triangles.append(Triangle(lower[nxt_segments], lower[i], bottom_point))

        return all_triangles
