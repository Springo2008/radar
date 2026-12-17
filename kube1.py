import math
import random
import pygame as pg

winWidth = 1000
winHeight = 1000
wimDepth = 1000


FPS = 60


def angles_to_3d(radius, angle_h, angle_v):
    r_horizontal = radius * math.cos(angle_v)
    x = r_horizontal * math.cos(angle_h)
    y = radius * math.sin(angle_v)
    z = r_horizontal * math.sin(angle_h)
    return x, y, z
    
def d_to_angle(x,y,z):
    r_horizontal = math.hypot(x,z)
    radius1 = math.hypot(r_horizontal,y)
    angle_h1 = math.atan2(z,x)
    angle_v1 =math.atan2(y,r_horizontal)

    return radius1, angle_h1, angle_v1



class Window:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode((winWidth, winHeight))
        pg.display.set_caption("Kube")
        self.clock = pg.time.Clock()
        self.running = True

        self.spin = 0.0
    
    

class Kube:

    KANTER = [
        (0, 1), (1, 2), (2, 3), (3, 0),  # toppflate
        (4, 5), (5, 6), (6, 7), (7, 4),  # bunnflate
        (0, 4), (1, 5), (2, 6), (3, 7),  # vertikale kanter
    ]
    def __init__ (self,cx,cy,cz,size=2, farge = "yellow"):
        offsets = [(-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1)
                   
                (-1,-1,-1), (1,-1,-1), (1,-1,1),(-1,-1,1)
        ]

        self.pungter = [
        d_to_angle(cx+dx, cy+dy, cz+dz)
        for dx,dy,dz in offsets

        ]










        return False

    
            



    

      
    def run(self):
            while self.running:
                self.clock.tick(FPS)
    
                for event in pg.event.get():
                    if event.type == pg.QUIT:
                        self.running = False
                self.spin += 0.02
                self.screen.fill((30, 30, 30))
                self.draw()
                pg.display.flip()


    def projekt(self,x,y,z):
        z_cam = z + 10
        fov = 750

        sx = (x/ z_cam) * fov+ winHeight/2
        sy = (y / z_cam) * fov + winHeight / 2

        return sx,sy

    def draw(self):
        pg.draw.circle(self.screen,"red",(winWidth//2,winHeight//2),3)
    
       
        
        

        #for start, end in kanter:
            #pg.draw.line(self.screen, "yellow", start, end, 2)

         



Window().run()
pg.quit()