print("PIEDA PAPEL O TIJERA")
saldo=100
print("tu saldo es de:",saldo)
input("presiona enter para continuar")
apuesta=float(input("ingresa la cantidad de dinero que deseas apostar:"))
if apuesta>saldo:
    print("no tienes suficiente saldo para realizar esta apuesta")
elif apuesta<=0:
    print("la apuesta debe ser mayor a cero")
else:
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    jugador=int(input("ingresa tu eleccion (1, 2 o 3):"))
    import random
computadora = random.randint(1, 3)
opciones = ["Piedra", "Papel", "Tijera"]
print("La computadora eligió:", opciones[computadora - 1])
if jugador == computadora:
    print("Empataron, tu saldo sigue siendo de:",saldo)
elif jugador==1 and computadora==2:
    saldo-apuesta
    print("perdiste, tu nuevo saldo es de:",saldo)
else:
    saldo+=apuesta
    print("ganaste, tu nuevo saldo es de:",saldo)
while saldo>0:
        print("puedes seguir jugando")
        continuar=input("deseas seguir jugando? (si/no):")
        if continuar.lower()=="si":
            apuesta=float(input("ingresa la cantidad de dinero que deseas apostar:"))
            if apuesta>saldo:
                print("no tienes suficiente saldo para realizar esta apuesta")
            elif apuesta<=0:
                print("la apuesta debe ser mayor a cero")
            else:
                print("1. Piedra")
                print("2. Papel")
                print("3. Tijera")
                jugador=int(input("ingresa tu eleccion (1, 2 o 3):"))
                import random
                computadora = random.randint(1, 3)
                opciones = ["Piedra", "Papel", "Tijera"]
                print("La computadora eligió:", opciones[computadora - 1])
                if jugador == computadora:
                    print("Empataron, tu saldo sigue siendo de:",saldo)
                elif jugador==1 and computadora==2:
                    saldo-=apuesta
                    print("perdiste, tu nuevo saldo es de:",saldo)
                else:
                    saldo+=apuesta
                    print("ganaste, tu nuevo saldo es de:",saldo)
        else:
            print("gracias por jugar")
            break
else:
    print("te quedaste chiro, reune mas dinero para la proxima")
    