from graphics import rec, cir
from graphics.ThreeD_Graphics import cub, sphere

# Rectangle
l = 10
b = 5

print("Rectangle")
print("Area:", rec.area(l, b))
print("Perimeter:", rec.perimeter(l, b))

# Circle
r = 7

print("\nCircle")
print("Area:", cir.area(r))
print("Perimeter:", cir.perimeter(r))

# Cuboid
l = 10
b = 5
h = 4

print("\nCuboid")
print("Surface Area:", cub.area(l, b, h))
print("Perimeter:", cub.perimeter(l, b, h))

# Sphere
r = 7

print("\nSphere")
print("Surface Area:", sphere.area(r))
print("Perimeter:", sphere.perimeter(r))

