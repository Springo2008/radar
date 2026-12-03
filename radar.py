import pygame as pg
import math
import random

winWidth = 600
winHeight = 600

#variabler til rotasjon
winCenter = (winHeight/2 , winWidth/2)
winEdge = (300, (winWidth))

class RadarApp:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode((winWidth,winHeight))
        pg.display.set_caption("Radar")
        self.running = True

        self.radius = winHeight * 0.45
        self.angle = 0
        self.total = 0

        self.enemies=[]

        self.text = "AN/MPQ-64F1"
        self.targets = (f"TG:{self.total}")
        

    def run(self):
        while self.running:
            pg.time.delay(60) #"Fps = Ticks"

            for event in pg.event.get():
                if event.type ==pg.QUIT:
                    self.running = False
                    
            self.screen.fill((30,30,30))
            self.angle += 0.04
            self.update_end()
            self.draw_backgroud()
            self.spawn()
            self.draw_radar()
            pg.display.flip()

    def update_end(self):

        self.end = ( 
            winCenter[0] + self.radius * math.cos(self.angle), #Horisontal kordinat
            winCenter[1] + self.radius * math.sin(self.angle),   #Vertikal kordinat
        )

    def spawn(self):
            if random.randint(0,30) ==30:
                distance = random.uniform(0.1, 0.9)
                x = winCenter[0] + (self.end[0] - winCenter[0]) * distance
                y = winCenter[1] + (self.end[1] - winCenter[1]) * distance
                self.enemies.append((int(x),int(y)))
                self.total += 1
                
            self.time = random.uniform(120,180)
    
    def draw_backgroud(self):
        pg.draw.circle(self.screen, (0,0,0), ((winWidth/2),(winHeight/2)),(winHeight*0.45))


    #Funksjon som tegner på skjermen
    def draw_radar(self):
        
      

        font = pg.font.SysFont("Arial", 30)

        text_surface = font.render(self.text, True, "white")
        self.targets = (f"TG:{len(self.enemies)}")
        targets_surface = font.render(self.targets, True, "white")

        self.screen.blit(text_surface, (10,10))
        self.screen.blit(targets_surface,(10,50))


        #Tegner "Enemy" fra listen "enemies"
        for enemy in self.enemies:
            pg.draw.circle(self.screen, "red", enemy, 5)

        #Bakgrunns sirkelen
        

       
        pg.draw.line(self.screen, "green", winCenter, self.end, 1)

        #Linjer på radaren, Avstands 
        pg.draw.circle(self.screen, "darkgreen", (winCenter), radius=(winHeight*0.45)/4, width=1)
        pg.draw.circle(self.screen, "darkgreen", (winCenter), radius=(winHeight*0.45)/2, width=1)
        pg.draw.circle(self.screen, "darkgreen", (winCenter), radius=(winHeight*0.45)*(3/4), width=1)
        pg.draw.circle(self.screen, "darkgreen", (winCenter), radius=(winHeight*0.45), width=1)

        #Ytter linja
        pg.draw.line(self.screen, "green", winCenter, self.end, 1)


        #Oppdater display
        pg.display.update()

    
    
   
app = RadarApp()
app.run()
pg.quit()