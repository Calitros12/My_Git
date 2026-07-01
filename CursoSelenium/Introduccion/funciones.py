def suma(*args):
    resultado=0
    for n in args:
        resultado= resultado +n
    print("El resultado: " + str(resultado))
    return resultado


suma(5,9)