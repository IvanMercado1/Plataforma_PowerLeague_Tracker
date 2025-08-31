import csv
from nodo import Nodo
from individual import Individual
from equipo import Equipo

class GestorJugadores:
    __comienzo: Nodo
    __actual: Nodo
    __indice: int
    __tope: int

    def __init__(self):
        self.__comienzo=None
        self.__actual=None
        self.__tope = 0           
        self.__indice = 0         

    def __iter__(self):
        return self

    def __next__(self):
        if self.__indice==self.__tope:
            self.__actual=self.__comienzo
            self.__indice=0
            raise StopIteration
        else:
            self.__indice+=1
            dato = self.__actual.getDato()
            self.__actual=self.__actual.getSiguiente()
        return dato
    
    def agregar_jugador(self, jugador):   
        nodo = Nodo(jugador)
        nodo.setSiguiente(self.__comienzo)
        self.__comienzo=nodo
        self.__actual=nodo
        self.__tope+=1

    def cargar_jugadores(self):
        archivo = open("Jugadores.csv", "r", encoding="utf-8-sig")
        reader = csv.reader(archivo, delimiter=";")
        next(reader)
        for fila in reader:
            if fila[0] == "I":
                unIndividual = Individual(fila[1], fila[2], fila[3], fila[4], int(fila[5]), int(fila[6]))
                self.agregar_jugador(unIndividual)
            elif fila[0] == "E":
                unEquipo = Equipo(fila[1], fila[2], fila[3], fila[4])
                self.agregar_jugador(unEquipo)
        archivo.close()


    def buscar_jugador(self, nick):
        encontrado = False
        actual = self.__comienzo
        while actual is not None and not encontrado:
            jugador = actual.getDato()
            if jugador.get_nick() == nick:
                encontrado = True
            else:
                actual = actual.getSiguiente()
        if encontrado:
            aux = actual
        else: 
            aux = None
        return aux
       
    def cargar_partidas(self):
        archivo1 = open("Partidas.csv", "r", encoding="utf-8-sig")
        reader = csv.reader(archivo1, delimiter=";")
        next(reader)
        for fila in reader: 
            aux = self.buscar_jugador(fila[0])
            if aux is not None:
                aux.getDato().agregar_partida(fila[1], fila[2], int(fila[3]))
            else:
                print("No se encontró jugador para cargar la partida")
        archivo1.close()
    
        
    def mostrar_nicks(self, puntaje):
        for n in self:
            if n.get_puntaje() >= puntaje:
                print(n.get_nick())
    

            
    def datos_jugador(self, nomb):
        aux = self.buscar_jugador(nomb)
        if aux is not None:
            if isinstance(aux.getDato(), Equipo):
                print("Rol de equipo: {}, Puntaje: {}".format(aux.getDato().get_rol(), aux.getDato().get_puntaje()))
                print("Historial de Partidas Jugados:")
                aux.getDato().mostrar_historial()
            else:
                print("El jugador es de tipo individual")
        else:
            raise ValueError
    

    def repetido(self, nomb):
        repetido = False
        actual = self.__comienzo
        while actual is not None and not repetido:
            jugador = actual.getDato()
            if jugador.get_nick() == nomb:
                repetido = True
            else:
                actual = actual.getSiguiente()
        return repetido

    
    def agregar_medio(self, nomb, juego, nivel, modalidad, torneos, rendimiento, indice):    
        if indice < 0 or indice > self.__tope:
            raise IndexError  

        if self.repetido(nomb) == False:
            unJugador = Individual(nomb, juego, nivel, modalidad, torneos, rendimiento)
            nuevo_nodo = Nodo(unJugador)
        else: 
            raise ValueError

        if indice == 0:
            nuevo_nodo.setSiguiente(self.__comienzo)
            self.__comienzo = nuevo_nodo
            self.__actual= nuevo_nodo
            
        else:
            actual = self.__comienzo
            contador = 0
            while contador < indice - 1:        
                actual = actual.getSiguiente()
                contador += 1
            nuevo_nodo.setSiguiente(actual.getSiguiente())
            actual.setSiguiente(nuevo_nodo)
        self.__tope += 1   
            
        