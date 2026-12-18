from geometry import Vector3, Triangle


class Shape:
    def triangles(self):
        raise NotImplementedError("child must do this")

    def surface_area(self):
        all_triangles = self.triangles()
        area = 0
        for t in all_triangles:
            area += t.area()

        return area


class Box(Shape):
    def __init__(self, width, depth, height):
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

        low_square = [Triangle(p1 , p2, p3), Triangle(p2, p3, p4)]
        top_square = [Triangle(p5 , p6, p7), Triangle(p6, p7, p8)]
        left_square = [Triangle(p1, p3, p5), Triangle(p3, p5, p7)]
        right_square = [Triangle(p2, p4, p6), Triangle(p4, p6, p8)]
        back_square = [Triangle(p3, p4, p7), Triangle(p4, p7, p8)]
        front_square = [Triangle(p1, p2, p5), Triangle(p2, p5, p6)]

        all_triangles = (
            low_square + top_square +
            front_square + back_square +
            left_square + right_square
        )

        return all_triangles
    
