from jugador import Jugador

class Individual(Jugador):
    __modalidad: str
    __torneos: int
    __rendimiento: int

    def __init__(self, nick, juego, nivel, modalidad, torneos, rendimiento):
        super().__init__(nick, juego, nivel)
        self.__modalidad = modalidad
        self.__torneos = torneos
        self.__rendimiento = rendimiento

    def get_modalidad(self):
        return self.__modalidad

    def get_torneos(self):
        return self.__torneos

    def get_rendimiento(self):
        return self.__rendimiento

    def get_tipo(self):
        return "Jugador Individual"
    
    def condicion(self):
        punt = (self.__torneos * 50) + (self.__rendimiento * 2)
        return punt
    