from math import cos, sin, pi
from itertools import product
title='A staircase of product expectations'
subtitle='Q4071'
formula='Heights are zero or one half'
alt='Each grid point represents a product state indexed by i and j. The raised points have i less than j. Along a row the sequence eventually has height one half. Along a column it eventually has height zero.'
notes=['Each grid point represents a product state', 'indexed by i and j. The raised points have i', 'less than j. Along a row the sequence', 'eventually has height one half. Along a column', 'it eventually has height zero.']
lines=[]
dots=[]
labels=[]
size = 5
for i, j in product(range(size), repeat=2):
    x, y = (i-2)*.46, (j-2)*.46
    bottom = (x,y,-.35)
    top = (x,y,.25 if i<j else -.35)
    if i<j:
        lines.append(("tangent", [bottom,top]))
    dots.append(("focus" if i<j else "open", top))
for i in range(size):
    q = (i-2)*.46
    lines.extend([("grid", [(q,-.92,-.35),(q,.92,-.35)]),
                  ("grid", [(-.92,q,-.35),(.92,q,-.35)])])
labels.extend([("i", (1.05,-1.05,-.35), 2, 0),
               ("j", (-.92,1.1,-.35), 2, 0)])
