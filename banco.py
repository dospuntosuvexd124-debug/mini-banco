saldo = 5000
pin = 1234
intento = 1
salida = False


# FUNCIONES

def consultar_saldo(saldo):
    print("Tu saldo es:", saldo)


def depositar(saldo):
    deposito = int(input("Introduce la cantidad a depositar: "))

    if deposito <= 0:
        print("Cantidad no válida")
        return saldo

    saldo = saldo + deposito
    return saldo


def retirar(saldo):
    retiro = int(input("¿Cuánto quieres retirar? "))

    if retiro <= 0:
        print("Cantidad no válida")
        return saldo

    elif retiro > saldo:
        print("Saldo insuficiente")
        return saldo

    saldo = saldo - retiro
    return saldo


def cambiar_pin(pin):
    cambio = int(input("Inserta tu PIN actual: "))

    if cambio == pin:
        nuevo_pin = int(input("Inserta nuevo PIN: "))
        return nuevo_pin

    else:
        print("PIN incorrecto")
        return pin


# COMPROBAR PIN

while intento <= 3:

    pasword = int(input("Introduce tu PIN: "))

    if pin == pasword:
        print("Acceso concedido")
        break

    else:
        intento = intento + 1

        if intento == 4:
            print("Cuenta bloqueada")
            salida = True


# CAJERO

while salida == False:

    consola = int(input(
        "1. Consultar saldo\n"
        "2. Depositar dinero\n"
        "3. Retirar dinero\n"
        "4. Cambiar PIN\n"
        "5. Salir\n"
    ))

    if consola == 1:
        consultar_saldo(saldo)

    elif consola == 2:
        saldo = depositar(saldo)

    elif consola == 3:
        saldo = retirar(saldo)

    elif consola == 4:
        pin = cambiar_pin(pin)

    elif consola == 5:
        break

    else:
        print("Opción no válida")