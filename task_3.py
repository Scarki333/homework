class Rectangle:
    def __init__(self, height, width):
        self.height = height
        self.width = width
    
    def area(self):
        area = self.height * self.width
        return area
    
    def perimeter(self):
        perimeter = 2 * (self.height + self.width)
        return perimeter
    
    def is_square(self):
        if self.height == self.width:
            return 'Это квадрат'
        else:
            return 'Это не квадрат'
    
    def rotate(self):
        self.width, self.height = self.height, self.width
rect = Rectangle(3, 2)
print(f'Площадь: {rect.area()}')
print(f'Периметр: {rect.perimeter()}')
rect.is_square()
print(f'До переворота: высота {rect.height} ширина {rect.width}')
rect.rotate()
print(f'После переворота: высота {rect.height} ширина {rect.width}')
    
    