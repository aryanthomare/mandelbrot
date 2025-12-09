import sys
import random
import pygame
from pygame.locals import *
import math
from pygame import gfxdraw
from copy import deepcopy
import numba
x = 200
y = 200
white = (255,255,255)
green = (165,238,93)
pink = (245,212,229)
red = (230,69,83)
blue = (85,75,230)
black = (0,0,0)
grey = (130,130,130)
pygame.init()
width, height = 1800,900
screen = pygame.display.set_mode((width,height))

#300 150
pygame.display.set_caption('ptree')

fpsClock = pygame.time.Clock()

def backg1():
    screen.fill(white)



maxit = 80
xscale = 5
yscale = 3
@numba.jit(nopython=True)
def mapcord(i,istart,iend,ostart,oend):
    return ostart + ((oend - ostart) / (iend - istart)) * (i - istart)

@numba.jit(nopython=True)
def maxiterfunc(a,b):
    z = 0
    c = 0
    for x in range(maxit):
        try:
            z = (z**3)/(1+z**2+z) + complex(a,b)
        except:
            print(z,a,b)
        c+= 1
        if abs(z) > 2:
            return c
    return maxit
ofsetx = 0
def mb():
    startx = int(xscale)/2
    starty = int(yscale)/2
    for x in range(1801):
        for y in range(901):
            nx = mapcord(x + ofsetx, 1800, 0, xscale/2, -xscale/2)
            ny = mapcord(y, 900, 0, yscale/2, -yscale/2)
            n = maxiterfunc(nx,ny)
            drawpix(n,nx,ny)

def drawpix(n,nx,ny):
    if n == maxit:
        gfxdraw.pixel(screen, round(mapcord(nx, -xscale / 2, xscale / 2, 1800, 0)) + round(ofsetx),
                      round(mapcord(ny, -yscale / 2, yscale / 2, 900, 0)), black)
    else:
        gfxdraw.pixel(screen, round(mapcord(nx, -xscale / 2, xscale / 2, 1800, 0)) + round(ofsetx),round(mapcord(ny, -yscale / 2, yscale / 2, 900, 0)), (255- ((n / 255) * 242), 255- ((n / 255) * 242), ((n / 255) * 242)))
    
while True:
    xcord, ycord = pygame.mouse.get_pos()
    backg1()
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                ofsetx += 100
            if event.button == 3:
                ofsetx -= 100
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                xscale-=0.01
                yscale-=0.01
    mb()
    print(ofsetx)
    fpsClock.tick(30)
    pygame.display.update()

