import math
import random
import pygame as pg

winWidth = 800
winHeight = 800
wimDepth = 800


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
    
        
        #Topp
        self.r1, self.h1, self.v1 = d_to_angle(-1, -1, -1)
        self.r2, self.h2, self.v2 = d_to_angle(1, -1, -1)
        self.r3, self.h3, self.v3 = d_to_angle(1, -1, 1)
        self.r4, self.h4, self.v4 = d_to_angle(-1, -1, 1)

        # Bunn
        self.r5, self.h5, self.v5 = d_to_angle(-1, 1, -1)
        self.r6, self.h6, self.v6 = d_to_angle(1, 1, -1)
        self.r7, self.h7, self.v7 = d_to_angle(1, 1, 1)
        self.r8, self.h8, self.v8 = d_to_angle(-1, 1, 1)

      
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
        z_cam = z + 4
        fov = 400

        sx = (x/ z_cam) * fov+ winHeight/2
        sy = (y / z_cam) * fov + winHeight / 2

        return sx,sy

    def draw(self):
        pg.draw.circle(self.screen,"red",(winWidth//2,winHeight//2),3)
        #brukte ai for å sette disse oppe, blir jevla mye arbeid å skrive hver
        p1 = self.projekt(*angles_to_3d(self.r1, self.h1 + self.spin, self.v1))
        p2 = self.projekt(*angles_to_3d(self.r2, self.h2 + self.spin, self.v2))
        p3 = self.projekt(*angles_to_3d(self.r3, self.h3 + self.spin, self.v3))
        p4 = self.projekt(*angles_to_3d(self.r4, self.h4 + self.spin, self.v4))

    
        p5 = self.projekt(*angles_to_3d(self.r5, self.h5 + self.spin, self.v5))
        p6 = self.projekt(*angles_to_3d(self.r6, self.h6 + self.spin, self.v6))
        p7 = self.projekt(*angles_to_3d(self.r7, self.h7 + self.spin, self.v7))
        p8 = self.projekt(*angles_to_3d(self.r8, self.h8 + self.spin, self.v8))

      

        # 4 diagonaler som krysser origo (0, 0, 0)
        pg.draw.line(self.screen, "green", p1, p7, 1)
        pg.draw.line(self.screen, "red", p2, p8, 1)
        pg.draw.line(self.screen, "cyan", p3, p5, 1)
        pg.draw.line(self.screen, "magenta", p4, p6, 1)

       
        kanter = [
            (p1, p2), (p2, p3), (p3, p4), (p4, p1),  # toppflate
            (p5, p6), (p6, p7), (p7, p8), (p8, p5),  # bunnflate
            (p1, p5), (p2, p6), (p3, p7), (p4, p8),  # vertikale
        ]

        for start, end in kanter:
            pg.draw.line(self.screen, "yellow", start, end, 2)

         



Window().run()
pg.quit()