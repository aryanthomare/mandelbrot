import sys
import random
import pygame
from pygame.locals import *
import math
from pygame import gfxdraw
from copy import deepcopy
from colour import Color
yell = Color("yellow")
oran = Color("orange")
red = Color("red")
purpl = Color("purple")
blue = Color("blue")
green = Color("green")
x = 200
y = 200
b2 = Color('black')
w2 = Color('white')
import numpy as np
white = (255, 255, 255)
# green = (165, 238, 93)
# pink = (245, 212, 229)
# red = (230, 69, 83)
# blue = (85, 75, 230)
black = (0, 0, 0)
# grey = (130, 130, 130)
pygame.init()
width, height = 1000,1000
screen = pygame.display.set_mode((width, height))


wrld = []
for j in range(height):
    r = []
    for i in range(width):
        r.append(0)
    wrld.append(r)



# 300 150
pygame.display.set_caption('mbcolor')

fpsClock = pygame.time.Clock()


def backg1():
    screen.fill(white)
def grad(c1,c2,num):
    dr = c2[0] - c1[0]
    dg = c2[1] - c1[1]
    db =  c2[2] - c1[2]
    lt=[]
    for x in range(num):
        lt.append((round(c1[0] + dr/num*x),round(c1[1] + dg/num*x),round(c1[2] + db/num*x)))
    return lt

maxit = 200
xscale = 2


num = 500

# l1 = grad(tuple(255*x for x in b2.rgb),tuple(255*x for x in purpl.rgb),num)
# l2 = grad(tuple(255*x for x in purpl.rgb),tuple(255*x for x in red.rgb),num)
# l3 = grad(tuple(255*x for x in red.rgb),tuple(255*x for x in green.rgb),num)
# l4 = grad(tuple(255*x for x in green.rgb),tuple(255*x for x in blue.rgb),num)
# l5 = grad(tuple(255*x for x in blue.rgb),tuple(255*x for x in w2.rgb),num)
# l5 = grad(tuple(255*x for x in w2.rgb),tuple(255*x for x in blue.rgb),num)
l1 = grad((250, 254, 255),(0, 106, 122),num)

colors = l1


def mapcord(i, istart, iend, ostart, oend):
    return ostart + ((oend - ostart) / (iend - istart)) * (i - istart)


def maxiterfunc(a, b):
    z = 0
    c = 0
    for x in range(maxit):
        z = z**2 + complex(a, b)
        c += 1
        if abs(z) > 2:
            return c,z
    return maxit,z

multfac = height/width
ofsetx = 0
originnew = [-1, 0]
xa,ya = 0,0




def mb(xscale,origin,wrld):
    for x in range(width):
        for y in range(height):
            nx,ny = mapcord(x,0,width,-xscale+ origin[0],xscale + origin[0]),mapcord(y,0,height,-xscale*multfac + origin[1],xscale*multfac + origin[1])
            res,ab = maxiterfunc(nx,ny)
            if res == maxit:
                #screen.set_at((x, y), (0,0,0))
                wrld[y][x] = (0,0,0)
            else:
                #col = (255/math.log(maxit + 1)) * math.log(res)
                col = colors[round(res/maxit * len(colors))-1]
                #print(col)
                #screen.set_at((x, y), col)
                wrld[y][x] = col
    return wrld

def qmanagement(que,xscale,originnew):
    for each in que:
        if each == 0:
            xscale *= 0.5
        if each == 1:
            xscale *= 2

        if each == 2:
            originnew = [originnew[0], originnew[1] - (xscale * multfac) / 9]

        if each == 3:
            originnew = [originnew[0], originnew[1] + (xscale * multfac) / 9]

        if each == 4:
            originnew = [originnew[0] - xscale / 18, originnew[1]]
        if each == 5:
            originnew = [originnew[0] + xscale / 18, originnew[1]]
        if each == 6:
            print('PIC!')
            pygame.image.save(screen, f"screenshot{str(time.time())[-4:]}.jpeg")

    return [],xscale,originnew

#[-1, -0.3333333333333333] 0.5
#[-0.34722222222222227, 0.8750000000000002] 0.125
def drawwrld(wrld):
    for counter in range(len(wrld)):
        for c2 in range(len(wrld[0])):
            screen.set_at((c2, counter), wrld[counter][c2])


from PIL import Image

wrld = mb(xscale, originnew,wrld)
import time
while True:
    que = []

    xcord, ycord = pygame.mouse.get_pos()
    for event in pygame.event.get():

        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                nx, ny = mapcord(xcord, 0, width, -xscale + originnew[0], xscale + originnew[0]), mapcord(ycord, 0, height,
                                                                                                -xscale * multfac +
                                                                                                originnew[1],
                                                                                                xscale * multfac +
                                                                                                originnew[1])
                print(nx,ny)
                originnew=[nx,ny]
                que.append(10)

                #print("click")

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                que.append(0)
            if event.key == pygame.K_o:
                que.append(1)


            if event.key == pygame.K_UP:
                que.append(2)

                print('up')

            if event.key == pygame.K_DOWN:
                que.append(3)


                print("down")
            if event.key == pygame.K_LEFT:
                que.append(4)

                print('l')
            if event.key == pygame.K_RIGHT:
                que.append(5)
            if event.key == pygame.K_m:
                que.append(6)

    print(originnew,xscale)
    #backg1()

    if que != []:
        wrld = mb(xscale,originnew,wrld)
    drawwrld(wrld)
    que,xscale,originnew = qmanagement(que,xscale,originnew)
    fpsClock.tick(10)
    pygame.display.update()