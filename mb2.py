import sys
import random
import pygame
from pygame.locals import *
import math
from pygame import gfxdraw
from copy import deepcopy

x = 200
y = 200
white = (255, 255, 255)
green = (165, 238, 93)
pink = (245, 212, 229)
red = (230, 69, 83)
blue = (85, 75, 230)
black = (0, 0, 0)
grey = (130, 130, 130)
pygame.init()
width, height = 1800, 900
screen = pygame.display.set_mode((width, height))

# 300 150
pygame.display.set_caption('ptree')

fpsClock = pygame.time.Clock()


def backg1():
    screen.fill(white)


maxit = 250
xscale = 2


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

multfac = 10/20
ofsetx = 0
originnew = [-1,0]
xa,ya = 0,0
def mb(xscale,origin):
    for x in range(1800):
        for y in range(900):
            nx,ny = mapcord(x,0,1800,-xscale+ origin[0],xscale + origin[0]),mapcord(y,0,900,-xscale*multfac + origin[1],xscale*multfac + origin[1])
            res,ab = maxiterfunc(nx,ny)
            if res == maxit:
                screen.set_at((x, y), (0,0,0))
            else:
                col = (255/math.log(maxit + 1)) * math.log(res)
                screen.set_at((x, y), ( col,col,col))




while True:
    xcord, ycord = pygame.mouse.get_pos()
    backg1()
    for event in pygame.event.get():

        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                originnew = [mapcord(xcord,0,1800,-xscale+ originnew[0],xscale + originnew[0]),mapcord(ycord,0,900,-xscale * multfac+ originnew[1],xscale *multfac + originnew[1])]

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                xscale *= 0.5
            if event.key == pygame.K_o:
                xscale *= 2
            if event.key == pygame.K_UP:
                print('up')
                originnew = [originnew[0],originnew[1] - (xscale*multfac )/9]

            if event.key == pygame.K_DOWN:
                originnew = [originnew[0],originnew[1] + (xscale*multfac )/9]

                print("down")
            if event.key == pygame.K_LEFT:
                print('l')
                originnew = [originnew[0] - xscale/18,originnew[1]]
            if event.key == pygame.K_RIGHT:
                originnew = [originnew[0] + xscale/18,originnew[1]]

    print(originnew,xscale)
    mb(xscale,originnew)
    fpsClock.tick(10)
    pygame.display.update()

