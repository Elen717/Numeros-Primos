import math

numerosPrimos = []
numero = 2

def salvarPrimos(numerosPrimos):
    arquivo=open("Primos.txt","w")
    for i in numerosPrimos:
        arquivo.write(str(i)+"\n")
    print("Arquivo Salvo")

def ehPrimo(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

while True:
    if ehPrimo(numero):
        numerosPrimos.append(numero)
    if len(numerosPrimos) == 1000000:
        break
    numero += 1

print("1000 primeiros primos:", numerosPrimos)
salvarPrimos(numerosPrimos)