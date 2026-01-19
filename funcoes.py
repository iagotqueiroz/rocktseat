def olaMundo():
    print('Olá, mundo!')

def olaPessoa(nome):
    print(f'olá, {nome}!')

def dobro(numero):
    return numero * 2

def multiplicaDoisNumeros(a, b = 2):
    """Multiplica Dois números"""
    return a * b


x = 5 #Variável Global
def soma():
    x = 10 #Variável Local
    print(x)
    return x + 1
soma()
print(x)