import abc
from abc import ABC

class Jugador(ABC):
    __pais = "Argentina"
    __nick: str
    __juego: str
    __nivel: str

    def __init__(self, nick, juego, nivel):
        self.__nick = nick
        self.__juego = juego
        self.__nivel = nivel
    
    def get_nick(self):
        return self.__nick

    def get_juego(self):
        return self.__juego

    def get_nivel(self):
        return self.__nivel

    @classmethod
    def get_pais(cls):
        return cls.__pais
    
    @abc.abstractmethod
    def get_tipo(self):
        pass

    @abc.abstractmethod
    def condicion():
        pass

    def get_puntaje(self):
        if self.__nivel == "principiante":
            base = 100
        elif self.__nivel == "intermedio":
            base = 200
        else:
            base = 300
        return base + self.condicion()

    def __str__(self):
        return "Nickname: {}, Tipo: {}, Puntaje total: {}".format(self.get_nick(), self.get_tipo(), self.get_puntaje())