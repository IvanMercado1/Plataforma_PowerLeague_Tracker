from jugador import Jugador
from partida import Partida

class Equipo(Jugador):
    __historial: list
    __rol: str

    def __init__(self, nick, juego, nivel, rol):
        super().__init__(nick, juego, nivel)
        self.__historial = []
        self.__rol = rol

    def get_rol(self):
        return self.__rol
    
    def get_tipo(self):
        return "Jugador en equipo"
    
    def canti_vict(self):
        c = 0
        for p in self.__historial:
            if p.get_resultado() == "victoria":
                c += 1
        return c
    
    def min_jugados(self):
        c = 0
        for p in self.__historial:
            c += p.get_minutos()
        return c

    def condicion(self):
        if self.__rol == "lider":
            boni = 100
        elif self.__rol == "atacante":
            boni = 75
        elif self.__rol == "defensor":
            boni = 60
        else: 
            boni = 50
        
        c = self.canti_vict()
        d = self.min_jugados()
        puntaje = (50 * c) + d + boni
        return puntaje
    
    def mostrar_historial(self):
        for p in self.__historial:
            print(p)

    def agregar_partida(self, equipo, resultado, duracion):
        unaPartida = Partida(equipo, resultado, duracion)
        self.__historial.append(unaPartida)
    