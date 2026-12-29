class Shape:
    def __init__(self, color):
        self.color = color

    def area(self):
        return 0.0

    def describe(self):
        return f"{self.color} shape"

class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        return float(self.width * self.height)

    def describe(self):
        return f"{self.color} rectangle"

class Square(Rectangle):
    def __init__(self, color, side):
        super().__init__(color, side, side)

    def describe(self):
        return f"{self.color} square"

class RightTriangle(Shape):
    def __init__(self, color, base, height):
        super().__init__(color)
        self.base = base
        self.height = height

    def area(self):
        return float(0.5 * self.base * self.height)

    def describe(self):
        return f"{self.color} triangle"

def largest_shape(shapes):
    res = [None, -1]

    for shape in shapes:
        area = shape.area()
        if (res[1] < area):
            res[0] = shape
            res[1] = area

    return res[0]

def run_tests():
    assert (isinstance(Square("blue", 3), Rectangle) ) == True
    
    assert (isinstance(Square("blue", 3), Shape) ) == True

    s1 = Square("blue", 3)
    s2 = Square("red", 3)
    shapes = [s1, s2]
    assert largest_shape(shapes=shapes) == s1

    s1 = RightTriangle("rainbow", 1, 3)
    shapes = [s1]
    assert largest_shape(shapes=shapes) == s1

    assert largest_shape(shapes=[]) == None

    s1 = RightTriangle("rainbow", 2, 3)
    
    s2 = RightTriangle("rainbow", 3, 3)
    prev_shapes = [s1,s2]
    shapes = [s1,s2]
    largest_shape(shapes=shapes)
    assert (shapes == prev_shapes) == True

    shapes = [Rectangle("red", 4 ,5), Square("blue", 3), RightTriangle("green", 6 ,4)]
    assert largest_shape(shapes) == shapes[0]

if __name__ == "__main__":
    run_tests()

    inp = input()
    shapes = []
    
    for item in inp.split(";"):
        z = item.strip()
        if not z: continue
        info = z.split()
        addS = None
        
        if info[0] == "R":
            addS = Rectangle(info[1], float(info[2]), float(info[3]))
        if info[0] == "S":
            addS = Square(info[1], float(info[2]))
        if info[0] == "T":
            addS = RightTriangle(info[1], float(info[2]), float(info[3]))

        shapes.append(addS)

    best = largest_shape(shapes)
    print(f"{best.describe()} {best.area():.2f}" if best != None else "NONE")