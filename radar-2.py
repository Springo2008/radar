import pygame as pg
import math
import random

winWidth = 600
winHeight = 600

#variabler til rotasjon
winCenter = (winHeight/2 , winWidth/2)
winEdge = (300, (winWidth))


#Enemy
class Enemy:
    def __init__(self,x,y,time):
        self.x = x
        self.y = y
        self.time = random.randint(120,180)

    def draw(self, screen):
        pg.draw.circle(screen, "red", (int(self.x),int(self.y)),5)




class RadarApp:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode((winWidth,winHeight))
        pg.display.set_caption("Radar")
        self.running = True

        self.angle = 0
        self.total = 0

    def run(self):
        while self.running:
            pg.time.delay(60) #"Fps = Ticks"

            for event in pg.event.get():
                if event.type ==pg.QUIT:
                    self.running = False
                    
            self.screen.fill((30,30,30))
            self.angle += 0.04
            self.draw()
            pg.display.flip()


    #Funksjon som tegner på skjermen
    def draw(self):
        text = "AN/MPQ-64F1"
        targets = (f"TG:{self.total}")

        font = pg.font.SysFont("Arial", 30)

        text_surface = font.render(text, True, "white")
        targets_surface = font.render(targets, True, "white")

        self.screen.blit(text_surface, (10,10))
        self.screen.blit(targets_surface,(10,50))





        #Bakgrunns sirkelen
        pg.draw.circle(self.screen, (0,0,0), ((winWidth/2),(winHeight/2)),(winHeight*0.45))


        radius = winHeight * 0.45
        end_0 = ( 
            winCenter[0] + radius * math.cos(self.angle), #Horisontal kordinat
            winCenter[1] + radius * math.sin(self.angle),   #Vertikal kordinat
        )

        end_1 = ( 
            winCenter[0] + radius * math.cos(self.angle + math.pi/2), #Horisontal kordinat
            winCenter[1] + radius * math.sin(self.angle + math.pi/2),   #Vertikal kordinat
        )


        end_2 = ( 
            winCenter[0] + radius * math.cos(self.angle + math.pi), #Horisontal kordinat
            winCenter[1] + radius * math.sin(self.angle + math.pi),   #Vertikal kordinat
        )

        end_3 = ( 
            winCenter[0] + radius * math.cos(self.angle + 3*math.pi/2), #Horisontal kordinat
            winCenter[1] + radius * math.sin(self.angle + 3*math.pi/2),   #Vertikal kordinat
        )

        pg.draw.line(self.screen, "green", end_3, end_0, 1)
        pg.draw.line(self.screen, "green", end_0, end_1, 1)
        pg.draw.line(self.screen, "green", end_1, end_2, 1)
        pg.draw.line(self.screen, "green", end_2, end_3, 1)

    
        pg.draw.line(self.screen, "green", winCenter, end_0, 1)







        #Oppdater display
        pg.display.update()

        #def enemy(self,x,y,count):
            #spawn randomly on the radar line, randit. 
            #uses the (x_1,y_1) and (x_2, y_2) from the radar sweep to find out where to be placed.
            

    
   
app = RadarApp()
app.run()
pg.quit()