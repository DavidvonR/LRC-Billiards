# LRCBillards.
# This program simulates a billards model for the LRC.

from turtle import Turtle
from turtle import *

# Set parameter values.
n = 300
k = 3
angle = 26.66

# Draw a unit square.
for i in range(1, 5, 1):
    forward(n)
    right(90)

# Draw a central square.
teleport(n / k, -n / k)
for i in range(1, 5, 1):
    forward(n / k)
    right(90)

# Teleport to the origin.
teleport(0, -n)
# Begin trajectory with specified angle.
left(angle)
while(0 <= xcor() <= n / k or n*(1 - 1 / k) <= xcor() <= n
      or -n / k <= ycor() <= 0 or -n <= ycor() <= -n*(1 - 1 / k)):
    # If close to boundary, slow down and bounce off.
    if(-n <= ycor() <= 10 - n or -10 <= ycor() <= 0
        or n - 10 <= xcor() <= n or 0 <= xcor() <= 10):
        forward(1)
        # If at x-boundary, bounce off.
        if(n < xcor()):
            teleport(x = n, y = ycor())
            right(180)
            right(2 * angle)
            forward(1)
        # If at x-boundary, bounce off.
        elif(xcor() < 0):
            teleport(x = 0, y = ycor())
            right(180)
            left(2 * angle)
            forward(1)
        # If at y-boundary, bounce off.
        elif(0 < ycor()):
            teleport(x = xcor(), y = 0)
            right(180)
            left(180 - 2 * angle)
            forward(1)
        # If at y-boundary, bounce off.
        elif(ycor() < -n):
            teleport(x = xcor(), y = -n)
            right(180)
            right(180 - 2 * angle)
            forward(1)
    else:
        forward(10)

   
