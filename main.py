from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def draw(self):
        pass


class Circle(Shape):
    def draw(self):
        return "Drawing a Circle"

class Square(Shape):
    def draw(self):
        return "Drawing a Square"

class Rectangle(Shape):
    def draw(self):
        return "Drawing a Rectangle"

class ShapeFactory:
    @staticmethod
    def get_shape(shape_type:str) -> Shape:
        shape_type = shape_type.lower()
        if shape_type == "circle":
            return Circle()
        elif shape_type == "square":
            return Square()
        elif shape_type == "rectangle":
            return Rectangle()
        else:
            raise ValueError(f"Unknown shape type: {shape_type}")


if __name__ == "__main__":
    factory = ShapeFactory()

    shapes_to_draw = ["circle", "square", "rectangle"]

    for s in shapes_to_draw:
        shape = factory.get_shape(s)
        print(shape.draw())