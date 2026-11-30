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
        end = ( 
            winCenter[0] + radius * math.cos(self.angle), #Horisontal kordinat
            winCenter[1] + radius * math.sin(self.angle),   #Vertikal kordinat
        )
        pg.draw.line(self.screen, "green", winCenter, end, 1)


        #Linjer på radaren, Avstands 
        pg.draw.circle(self.screen, "darkgreen", (winCenter), radius=(winHeight*0.45)/4, width=1)
        pg.draw.circle(self.screen, "darkgreen", (winCenter), radius=(winHeight*0.45)/2, width=1)
        pg.draw.circle(self.screen, "darkgreen", (winCenter), radius=(winHeight*0.45)*(3/4), width=1)
        pg.draw.circle(self.screen, "darkgreen", (winCenter), radius=(winHeight*0.45), width=1)

        #Ytter linja
        pg.draw.line(self.screen, "green", winCenter, end, 1)

        #Oppdater display
        pg.display.update()

        #def enemy(self,x,y,count):
            #spawn randomly on the radar line, randit. 
            #uses the (x_1,y_1) and (x_2, y_2) from the radar sweep to find out where to be placed.
            

    
   
app = RadarApp()
app.run()
pg.quit()