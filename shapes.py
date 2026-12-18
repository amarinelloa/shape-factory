from geometry import Vector3, Triangle


class Shape:
    def triangles(self):
        raise NotImplementedError("child must do this")

    def surface_area(self):
        return self.area()


class Box:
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
        return low_square

box = Box(2, 3, 4)
print(len(box.triangles()))