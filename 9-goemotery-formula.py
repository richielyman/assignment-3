import math
r = float(input("enter the radius of the circle: "))

def area(r):
    a = math.pi * r * r
    return round(a, 3)
def circumference(r):
    c = 2 * math.pi * r
    return round(c, 3)


print ("\ncircle with radius", r, ":")
print ("Area =", area(r))
print ("Circumference =", circumference(r))