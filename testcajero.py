def mensajeError(msg):
    print("\n >>>", msg)
    input("Presione cualquier letra para continuar.")
    print("")

def leerFloat(msg):
    dato = float(input(msg))
    while dato < 0:
        mensajeError("Error. Valor invádlido")
        dato = float(input(msg))
    return dato


def depositarDinero():
    deposito = leerFloat("Ingrese el valor a depositar: ")
    while deposito <= 0:
        mensajeError ("Error, ingrese un deposito valido")
        deposito = int(input("Ingrese el valor a depositar"))
        nSaldo= nSaldo+ deposito
        nSaldo = nSaldo
        print("Deposito exitoso")
    return deposito

def retirarDinero():
    retiro = leerFloat("Ingrese el valor a retirar: ")
    while retiro > nSaldo or r <= 0:
        mensajeError ("Error, ingrese un retiro valido")
        retiro = int(input("Ingrese el valor a retirar"))
        nSaldo = retiro - nSaldo
        nSaldo = nSaldo
        print("Retiro exitoso")
    return retiro



def menu():
    print ("BIENVENIDO AL CAJERO AUTOMATICO")
    print ("1 Consultar saldo.")
    print ("2 Depositar dinero.")
    print ("3 Retira dinero.")
    print ("0 Salir.")


nSaldo = 1000
isActive = True
while isActive:
    print(menu())
    option=int(input("Ingrese una opcion: "))
    match option:
        case 1:
            print("Su nuevo saldo es: ", nSaldo)
        case 2:
            nSaldo= depositarDinero()
        case 3:
            nSaldo= retirarDinero()
        case 0:
            isActive=False
    print ("-------------")





