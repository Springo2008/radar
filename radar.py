import math
import random
import pygame as pg

winWidth = 800
winHeight = 800

winCenter = (winHeight / 2, winWidth / 2)
winEdge = (300, winWidth)

FPS = 60

class RadarApp:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode((winWidth, winHeight))
        pg.display.set_caption("Radar")
        self.clock = pg.time.Clock()
        self.running = True

        self.radius = winHeight * 0.45
        self.angle = 0.0
        self.total = 0
        self.points = 0

        self.enemies = []

        self.text = "AN/MPQ-64F1"
        self.targets = f"TG:{self.total}"
        self.pText = f"XP: {self.points}"

    def run(self):
        while self.running:
            self.clock.tick(FPS)

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False

            self.screen.fill((30, 30, 30))
            self.angle += 0.04
            self.update_end()
            self.draw_backgroud()

            self.update_enemy()
            self.spawn()

            self.draw_radar()
            pg.display.flip()

    def update_end(self):
        self.end = (
            winCenter[0] + self.radius * math.cos(self.angle),
            winCenter[1] + self.radius * math.sin(self.angle),
        )

    def update_enemy(self):
        for enemy in self.enemies[:]:
            enemy.update()
            enemy.move_towards()
            if enemy.levetid <= 0:
                self.enemies.remove(enemy)
                self.update_point()

    def spawn(self):
        if random.randint(0, 90) == 30:
            distance = random.uniform(0.1, 0.9)

            x = winCenter[0] + (self.end[0] - winCenter[0]) * distance
            y = winCenter[1] + (self.end[1] - winCenter[1]) * distance

            self.enemies.append(Enemy(x, y, fps=FPS))
            self.total += 1

    def draw_backgroud(self):
        pg.draw.circle(self.screen, (0, 0, 0), winCenter, winHeight * 0.45)

    def update_point(self):
        self.points -= 1
        self.pText = f"XP: {self.points}"

    def draw_radar(self):
        font = pg.font.SysFont("Arial", 30)

        text_surface = font.render(self.text, True, "white")
        self.targets = f"TG:{len(self.enemies)}"

        targets_surface = font.render(self.targets, True, "white")
        points_surface = font.render(self.pText, True, "white")

        self.screen.blit(text_surface, (10, 10))
        self.screen.blit(targets_surface, (10, 50))
        self.screen.blit(points_surface, (10, winHeight - 40))

        for enemy in self.enemies:
            enemy.draw(self.screen)

        pg.draw.line(self.screen, "green", winCenter, self.end, 1)

        pg.draw.circle(self.screen, "darkgreen", winCenter, radius=(winHeight * 0.45) / 4, width=1)
        pg.draw.circle(self.screen, "darkgreen", winCenter, radius=(winHeight * 0.45) / 2, width=1)
        pg.draw.circle(self.screen, "darkgreen", winCenter, radius=(winHeight * 0.45) * (3 / 4), width=1)
        pg.draw.circle(self.screen, "darkgreen", winCenter, radius=(winHeight * 0.45), width=1)

        pg.draw.line(self.screen, "green", winCenter, self.end, 1)


class Enemy:
    def __init__(self, x, y, fps=FPS):
        self.x = float(x)
        self.y = float(y)
        self.max_levetid = random.randint(3 * fps, 5 * fps)
        self.levetid = self.max_levetid
        self.farge = 255.0
        self.speed = 0.2

    def update(self):
        if self.levetid > 0:
            self.levetid -= 1
        self.farge = 255.0 * (self.levetid / self.max_levetid)

    def move_towards(self):
        dx = winCenter[0] - self.x
        dy = winCenter[1] - self.y
        distance = math.hypot(dx, dy)

        if self.levetid > 0 and distance > 0:
            step = min(self.speed, distance)
            self.x += (dx / distance) * step
            self.y += (dy / distance) * step

    def draw(self, screen):
        pg.draw.circle(screen, (int(self.farge), 0, 0), (int(self.x), int(self.y)), 5)


RadarApp().run()
pg.quit()