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
num = 300


def grad(c1,c2,num):
    dr = c2[0] - c1[0]
    dg = c2[1] - c1[1]
    db =  c2[2] - c1[2]
    lt=[]
    for x in range(num):
        lt.append((round(c1[0] + dr/num*x),round(c1[1] + dg/num*x),round(c1[2] + db/num*x)))
    return lt


l1 = grad((209,190,168),(100, 100, 100),num)
l2=grad((100,100,100),(0,0,0),20)
colors = l1+l2

maxit = 200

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
f = 3




resx = 1707*f

resy = 1067*f

world = []
for x in range(resy):
    world.append([])

    for y in range(resx):
        world[x].append([])

    print(x)
print('pt2')
#originnew = [-1, -0.3333333333333333]
#[-1.2152777777777788, 0.3402777777777777] 0.125



#[-0.34722222222222227, 0.8750000000000002] 0.125


#[-0.7893437500000001, 0.1607916666666666] 0.0078125

#[-0.7744687500000002, 0.13573958333333325] 0.0078125

xscale=2.25
origin = [-1.75,0]
multfac = resy/resx

import time
def makeworld():

    for x in range(resx):
        for y in range(resy):
            nx,ny = mapcord(x,0,resx,-xscale+ origin[0],xscale + origin[0]),mapcord(y,0,resy,-xscale*multfac + origin[1],xscale*multfac + origin[1])

            n = maxiterfunc(nx,ny)
            if n == maxit:
                world[y][x] = [0,0,0]
            else:
                col = round(n/maxit * len(colors))
                world[y][x] = colors[col -1 if col >0 else col]
        print(x)
makeworld()

newworld = np.asarray(world)
im = Image.fromarray(np.uint8(newworld))
im.save(f"final{str(time.time())[-5:]}.jpeg")