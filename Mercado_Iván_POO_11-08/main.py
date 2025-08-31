from gestor_jugadores import GestorJugadores
from individual import Individual



def menu(op, gJ):
    if op == 1:
        puntaje = int(input("Ingrese puntaje: "))
        gJ.mostrar_nicks(puntaje)

    elif op == 2:
        for n in gJ:
            print(n)
    elif op == 3:
        nombre = input("Ingrese nickname: ")
        try:
            gJ.datos_jugador(nombre)
        except ValueError:
            print("El jugador no se encuentra en la lista")

    elif op == 4:
        nomb = input("Ingrese nickname del jugadro: ")
        juego = input("Ingrese el juego: ") 
        nivel = input("Ingrese el nivel: ") 
        modalidad = input("Ingrese la modalidad: ") 
        torneos= int(input("Ingrese los torneos ganados: "))
        rendimiento = int(input("Ingrese el rendimiento: "))
        #unJugador = Individual(nomb, juego, nivel, modalidad, torneos, rendimiento)
        indice = int(input("Ingrese un indice: "))
        try:
            gJ.agregar_medio(nomb, juego, nivel, modalidad, torneos, rendimiento, indice)
        except IndexError:
            print("La posición ingresada no es válida. No se pudo insertar el jugador.")
        except ValueError:
            print("Nickname repetido, intente con otro nickname")
    elif op == 5:
        print("Usted ha salido del programa.")
    else:
        print("Opción invalida. Por favor intente de nuevo.")


if __name__ == "__main__":
    gJ = GestorJugadores()
    gJ.cargar_jugadores()
    gJ.cargar_partidas()
    op = 0
    while op != 5:
        print("1. Mostrar jugadores con puntaje mayor o igual a ingresado")
        print("2. Mostrar datos jugadores")
        print("3. Mostrar datos de un jugador")
        print("4. Agregar nuevo jugador")
        print("5. Salir")
        op = int(input("Ingrese una opcion: "))
        menu(op, gJ)