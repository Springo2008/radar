# Prosjektskisse: Radarsimulator

Prosjektet er en radarsimulator laget i Python med Pygame. RadarApp tegner en radar med avstandssirkler og en roterende sveipelinje. Programmet oppretter tilfeldige mål som Enemy-objekter i enemies-listen.


## UML-diagram

Attributter er verdier og variabler som hører til `RadarApp`. Metoder er funksjoner som utfører oppgaver.

class RadarApp {
    Attributter:
    -screen
    -running
    -radius
    -angle
    -total
    -points
    -enemies
    -text
    -targets
    -pText
    -end

    Metoder:
    +__init__()
    +run()
    +update_end()
    +update_enemy()
    +spawn()
    +draw_backgroud()
    +update_point()
    +draw_radar()
}

class Enemy {
    Attributter:
    -x
    -y
    -levetid

    Metoder:
    +__init__()
    +update()
    +draw()
}

