import math
import random
import pygame as pg

winWidth = 800
winHeight = 800
wimDepth = 800


FPS = 60

class Window:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode((winWidth, winHeight))
        pg.display.set_caption("Kube")
        self.clock = pg.time.Clock()
        self.running = True
        self.radius = 1

       


      
    def run(self):
            while self.running:
                self.clock.tick(FPS)
    
                for event in pg.event.get():
                    if event.type == pg.QUIT:
                        self.running = False
    
                self.screen.fill((30, 30, 30))
                self.draw()
                pg.display.flip()

def angles_to_3d(radius, angle_h, angle_v):

    r_horizontal = radius * math.cos(angle_v)

    x = r_horizontal * math.cos(angle_h)

    y = radius * math.sin(angle_v)

    z = r_horizontal * math.sin(angle_h)

    return x, y, z
    
def d_to_angle(x,y,z):


    angle_h1 = math.asin(z/y)






    return radius1, angle_h1, angle_v1
        
        
         

    




Window().run()
pg.quit()