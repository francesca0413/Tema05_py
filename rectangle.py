class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    @property
    def width(self):
        return self._width
    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("width must be positive")
        self._width = value
    @property
    def height(self):
        return self._height
    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("height must be positive")
        self._height = value
    @property
    def area(self):
        return self._width * self._height
    @property
    def perimeter(self):
        return 2 * (self._width + self._height)

if __name__ == "__main__":
    rect = Rectangle(3, 4)
    print(rect.area)
    print(rect.perimeter)
    rect.width = 5
    print(rect.area)