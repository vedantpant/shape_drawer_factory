🏗️ Shape Factory – OOP + Factory Pattern in Python
📌 Project Overview

This project demonstrates the Factory Method Pattern using Python’s OOP principles.
The program creates different shapes (Circle, Square, Rectangle) without the client directly instantiating them.

Instead, a ShapeFactory decides which shape object to create based on input.
This decouples object creation from object usage, a key OOP & design pattern principle.

⚡ Key Concepts Covered

Abstract Base Classes (Shape) → enforces a draw() method.

Polymorphism → each shape implements its own draw() behavior.

Factory Pattern (ShapeFactory) → centralizes object creation.

Extensibility → add a new shape (e.g., Triangle) without touching client code.

📂 Project Structure
shape-factory-oop/
│── shape_factory.py   # Main implementation (Shape, Circle, Square, Rectangle, Factory)
│── README.md          # Project documentation

🖥️ Code Example
# Client Code
factory = ShapeFactory()
shapes_to_draw = ["circle", "square", "rectangle", "circle"]

for s in shapes_to_draw:
    shape = factory.get_shape(s)
    print(shape.draw())

✅ Sample Output
Drawing a Circle
Drawing a Square
Drawing a Rectangle
Drawing a Circle

🔮 Future Improvements

Add new shapes like Triangle, Hexagon, etc.

Extend ShapeFactory to read shapes from a JSON config file instead of hardcoding.

Use Python’s __subclasses__() for dynamic shape registration.

🎯 Learning Outcome

This project shows how abstraction, polymorphism, and factory patterns work together in Python.
It’s a step towards real-world design patterns like Payment Gateway Factory and Notification Sender.