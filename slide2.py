import math


def CircleArea(radius):
  area = math.pi * (radius**2)
  return area


r = float(input("Enter radius: "))
print("Circle Area =", CircleArea(r))