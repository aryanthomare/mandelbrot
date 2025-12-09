import sys
import random
import pygame
from pygame.locals import *
import math
from pygame import gfxdraw
from copy import deepcopy
import numpy as np
from PIL import Image
x = 200
y = 200
white = (255,255,255)
green = (165,238,93)
pink = (245,212,229)
red = (230,69,83)
blue = (85,75,230)
black = (0,0,0)
grey = (130,130,130)

from colour import Color
yell = Color("yellow")
oran = Color("orange")
red = Color("red")
purpl = Color("purple")
blue = Color("blue")
green = Color("green")
b2 = Color('black')
w2 = Color('white')
num = 30
import os
import time
name = str(time.time())[-4:]
os.mkdir(f"{name}")

amount = int(input("Iter: "))


def grad(c1,c2,num):
    dr = c2[0] - c1[0]
    dg = c2[1] - c1[1]
    db =  c2[2] - c1[2]
    lt=[]
    for x in range(num):
        lt.append((round(c1[0] + dr/num*x),round(c1[1] + dg/num*x),round(c1[2] + db/num*x)))
    return lt
l1 = grad(tuple(255*x for x in b2.rgb),tuple(255*x for x in purpl.rgb),num)
l2 = grad(tuple(255*x for x in purpl.rgb),tuple(255*x for x in red.rgb),num)
l3 = grad(tuple(255*x for x in red.rgb),tuple(255*x for x in green.rgb),num)
l4 = grad(tuple(255*x for x in green.rgb),tuple(255*x for x in blue.rgb),num)
l5 = grad(tuple(255*x for x in blue.rgb),tuple(255*x for x in w2.rgb),num)
l5 = grad(tuple(255*x for x in w2.rgb),tuple(255*x for x in blue.rgb),num)

colors = l1 + l2 + l3 + l4 + l5

maxit = 300

def mapcord(i,istart,iend,ostart,oend):
    return ostart + ((oend - ostart) / (iend - istart)) * (i - istart)
#[-1.4166666666666652, -0.01215277777777778] 0.03125 120
def maxiterfunc(a,b):
    z = 0
    c = 0
    for x in range(maxit):
        z = z**2 + complex(a,b)
        c+= 1
        if abs(z) > 2:
            return c
    return maxit
resx = 1800
resy = 900

# world = []
# for x in range(resy):
#     world.append([])
#
#     for y in range(resx):
#         world[x].append([])
#
#     print(x)
print('pt2')
#originnew = [-1, -0.3333333333333333]
#[-1.2152777777777788, 0.3402777777777777] 0.125
def makeworld(center,zoom,count):
    world = []
    for x in range(resy):
        world.append([])

        for y in range(resx):
            world[x].append([])

    for x in range(resx):
        for y in range(resy):
            nx = mapcord(x,0,resx,center[0]-zoom/2,center[0]+zoom/2)
            ny = mapcord(y,0,resy,center[1]-zoom/4,center[1]+zoom/4)


            n = maxiterfunc(nx,ny)
            if n == maxit:
                world[y][x] = [0,0,0]
            else:
                col = round(n/maxit * len(colors))
                world[y][x] =  colors[col -1 if col >0 else col]

    print(f'Done {count}')

    return world



def create(count,zoom):

    world = makeworld(center,zoom,count)

    newworld = np.asarray(world)
    im = Image.fromarray(np.uint8(newworld))
    st = str(time.time())[-4:]
    im.save(f"{name}\\scroll{count}-{st}.jpeg")
#[-0.759548611111112, 0.08461507161458329] 6.103515625e-05

start = 2
final = 6.103515625e-05
center= [-0.759548611111112, 0.08461507161458329]





for count in range(amount):

    zoom = start - ((count+1)/amount * (start-final))

    create(count,zoom)