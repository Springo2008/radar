# Prosjektskisse: Radarsimulator

Prosjektet er en radarsimulator laget i Python med Pygame. RadarApp tegner en radar med avstandssirkler og en roterende sveipelinje. Programmet forsøker å opprette tilfeldige mål, som lagres som koordinatpar i enemies-listen.


## UML-diagram


class RadarApp {
    -screen
    -running
    -radius
    -angle
    -total
    -enemies
    -text
    -targets
    -end
    +__init__()
    +run()
    +update_end()
    +spawn()
    +draw()
}

