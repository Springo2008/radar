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
        self.size = 0.0

        self.sizeF = math.sin(self.size)
    
        
        #Topp
        self.r1, self.h1, self.v1 = d_to_angle(-1, -1, -1)
        self.r2, self.h2, self.v2 = d_to_angle(1, -1, -1) 
        self.r3, self.h3, self.v3 = d_to_angle(1, -1, 1)
        self.r4, self.h4, self.v4 = d_to_angle(-1, -1, 1)


        self.cr1 , self.ch1 , self.cv1 = d_to_angle(-1,-3,-1)
        self.cr2 , self.ch2 , self.cv2 = d_to_angle(1,-3,-1)
        self.cr3 , self.ch3, self.cv3 = d_to_angle(1,-3,1)
        self.cr4 , self.ch4 , self.cv4 = d_to_angle(-1,-3,1)


        # Bunn
        self.r5, self.h5, self.v5 = d_to_angle(-1, 1, -1)
        self.r6, self.h6, self.v6 = d_to_angle(1, 1, -1)
        self.r7, self.h7, self.v7 = d_to_angle(1, 1, 1)
        self.r8, self.h8, self.v8 = d_to_angle(-1, 1, 1)

        self.br1, self.bh1, self.bv1 = d_to_angle(-1, 3, -1)
        self.br2, self.bh2, self.bv2 = d_to_angle(1, 3, -1)
        self.br3, self.bh3, self.bv3 = d_to_angle(1, 3, 1)
        self.br4, self.bh4, self.bv4 = d_to_angle(-1, 3, 1)

        # Venstre for b-kuben (x = -3, y = 1..3)
        self.lr1, self.lh1, self.lv1 = d_to_angle(-3, 1, -1)
        self.lr2, self.lh2, self.lv2 = d_to_angle(-3, 1, 1)
        self.lr3, self.lh3, self.lv3 = d_to_angle(-3, 3, 1)
        self.lr4, self.lh4, self.lv4 = d_to_angle(-3, 3, -1)

        # Høyre for b-kuben (x = 3, y = 1..3)
        self.rr1, self.rh1, self.rv1 = d_to_angle(3, 1, -1)
        self.rr2, self.rh2, self.rv2 = d_to_angle(3, 1, 1)
        self.rr3, self.rh3, self.rv3 = d_to_angle(3, 3, 1)
        self.rr4, self.rh4, self.rv4 = d_to_angle(3, 3, -1)

      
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
        #brukte ai for å sette disse oppe, blir jevla mye arbeid å skrive hver
        p1 = self.projekt(*angles_to_3d(self.r1, self.h1 + self.spin, self.v1))
        p2 = self.projekt(*angles_to_3d(self.r2, self.h2 + self.spin, self.v2))
        p3 = self.projekt(*angles_to_3d(self.r3, self.h3 + self.spin, self.v3))
        p4 = self.projekt(*angles_to_3d(self.r4, self.h4 + self.spin, self.v4))

    
        p5 = self.projekt(*angles_to_3d(self.r5, self.h5 + self.spin, self.v5))
        p6 = self.projekt(*angles_to_3d(self.r6, self.h6 + self.spin, self.v6))
        p7 = self.projekt(*angles_to_3d(self.r7, self.h7 + self.spin, self.v7))
        p8 = self.projekt(*angles_to_3d(self.r8, self.h8 + self.spin, self.v8))
        #Ikke disse
        c1 = self.projekt(*angles_to_3d(self.cr1, self.ch1 + self.spin, self.cv1))
        c2 = self.projekt(*angles_to_3d(self.cr2, self.ch2 + self.spin, self.cv2))
        c3 = self.projekt(*angles_to_3d(self.cr3, self.ch3 + self.spin, self.cv3))
        c4 = self.projekt(*angles_to_3d(self.cr4, self.ch4 + self.spin, self.cv4))

        b1 = self.projekt(*angles_to_3d(self.br1, self.bh1 + self.spin, self.bv1))
        b2 = self.projekt(*angles_to_3d(self.br2, self.bh2 + self.spin, self.bv2))
        b3 = self.projekt(*angles_to_3d(self.br3, self.bh3 + self.spin, self.bv3))
        b4 = self.projekt(*angles_to_3d(self.br4, self.bh4 + self.spin, self.bv4))

        l1 = self.projekt(*angles_to_3d(self.lr1, self.lh1 + self.spin, self.lv1))
        l2 = self.projekt(*angles_to_3d(self.lr2, self.lh2 + self.spin, self.lv2))
        l3 = self.projekt(*angles_to_3d(self.lr3, self.lh3 + self.spin, self.lv3))
        l4 = self.projekt(*angles_to_3d(self.lr4, self.lh4 + self.spin, self.lv4))

        # Høyre for b
        r1 = self.projekt(*angles_to_3d(self.rr1, self.rh1 + self.spin, self.rv1))
        r2 = self.projekt(*angles_to_3d(self.rr2, self.rh2 + self.spin, self.rv2))
        r3 = self.projekt(*angles_to_3d(self.rr3, self.rh3 + self.spin, self.rv3))
        r4 = self.projekt(*angles_to_3d(self.rr4, self.rh4 + self.spin, self.rv4)) 



      

        # 4 diagonaler som krysser origo (0, 0, 0)
        #pg.draw.line(self.screen, "green", p1, p7, 1)
        #pg.draw.line(self.screen, "red", p2, p8, 1)
        #pg.draw.line(self.screen, "cyan", p3, p5, 1)
        #pg.draw.line(self.screen, "magenta", p4, p6, 1)

     

       
        kanter = [
            (p1, p2), (p2, p3), (p3, p4), (p4, p1),  # toppflate
            (p5, p6), (p6, p7), (p7, p8), (p8, p5),  # bunnflate
            (p1, p5), (p2, p6), (p3, p7), (p4, p8),  # vertikale
            
            (c1,p1),(c2,p2),(c3,p3),(c4,p4),
            (c1,c2),(c2,c3),(c3,c4),(c4,c1),
            (b1,p5),(b2,p6),(b3,p7),(b4,p8),
            (b1,b2),(b2,b3),(b3,b4),(b4,b1),

            # Venstre side
            (l1, p5), (l2, p8), (l1, l2), (l1, l4), (l2, l3), (l3, l4),
            # Høyre side
            (p6, r1), (p7, r2), (r1, r2), (r1, r4), (r2, r3), (r3, r4),
            # Bunn (rett over fra venstre til høyre)
            (l4, r4), (l3, r3),
        ]

        for start, end in kanter:
            pg.draw.line(self.screen, "yellow", start, end, 2)

         



Window().run()
pg.quit()