

class Partida: 
    __equipo: str
    __resultado: str
    __duracion: int

    def __init__(self, equipo, resultado, duracion):
        self.__equipo = equipo
        self.__resultado = resultado
        self.__duracion = duracion

    def get_resultado(self):
        return self.__resultado
    
    def get_minutos(self):
        return self.__duracion
    
    def __str__(self):
        return "Equipo enemigo: {}, Resultado: {}, Duración: {}".format(self.__equipo, self.__resultado, self.__duracion)