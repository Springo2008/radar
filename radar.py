import pygame as pg
import math
import random

winWidth = 800 #må være en firkant, ujeve sider lager kluss med visning
winHeight = 800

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
        self.points = 0

        self.enemies=[]

        self.text = "AN/MPQ-64F1"
        self.targets = (f"TG:{self.total}")

        self.pText= (f"XP: {self.points}")
    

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

            self.update_enemy()
            self.spawn()

            self.draw_radar()
            pg.display.flip()

    def update_end(self):

        self.end = ( 
            winCenter[0] + self.radius * math.cos(self.angle), #Horisontal kordinat
            winCenter[1] + self.radius * math.sin(self.angle),   #Vertikal kordinat
        )

    def update_enemy(self):
        for enemy in self.enemies[:]:
            enemy.update()
            if enemy.levetid <= 0:
                self.enemies.remove(enemy)
                self.update_point()

    def spawn(self):
            if random.randint(0,30) ==30:

                distance = random.uniform(0.1, 0.9)

                x = winCenter[0] + (self.end[0] - winCenter[0]) * distance
                y = winCenter[1] + (self.end[1] - winCenter[1]) * distance

                self.enemies.append(Enemy(int(x), int(y)))
                self.total += 1
    
    def draw_backgroud(self):
        pg.draw.circle(self.screen, (0,0,0), (winCenter),(winHeight*0.45))

    def update_point(self):
        self.points -= 1
        self.pText = f"XP: {self.points}"

    #Funksjon som tegner på skjermen
    def draw_radar(self):

        font = pg.font.SysFont("Arial", 30)

        text_surface = font.render(self.text, True, "white")
        self.targets = (f"TG:{len(self.enemies)}")

        targets_surface = font.render(self.targets, True, "white")

        points_surface = font.render(self.pText,True , "white")

        self.screen.blit(text_surface, (10,10))
        self.screen.blit(targets_surface,(10,50))
        self.screen.blit(points_surface,(10, winHeight-40))

        #Tegner "Enemy" fra listen "enemies"
        for enemy in self.enemies:
            enemy.draw(self.screen)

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

class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.levetid = random.randint(120, 180)

    def update(self):
        self.levetid -= 1

    def draw(self, screen):
        pg.draw.circle(screen, "red", (self.x, self.y), 5)

    
   
RadarApp().run()
pg.quit()